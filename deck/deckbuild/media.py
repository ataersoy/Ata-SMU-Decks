"""Movies: find them in the old decks, convert them for PowerPoint, and look at them.

PowerPoint, on the Mac in particular, plays H.264 video with AAC audio (or none) in an
MP4 file. Anything else (AVI, DivX or other MPEG-4 Part 2 video, MOV, animated GIF) is
converted to that by prepare(), which slides.movie() calls for you.

    python -m deckbuild.media list [id ...] [--probe]   movies and GIFs in the catalogued decks
    python -m deckbuild.media frames <id> <slide> [--which N] [--count 6]
    python -m deckbuild.media frames <file>             frames across a movie on one image

`frames` is how to see what a movie shows without playing it: read the image it writes.

In a deck script:

    from deckbuild import media
    s.movie(media.from_deck("proposal25", 11), box=(...), alt="...")

ffmpeg comes from the imageio-ffmpeg package in the deck's Python environment; it has
no ffprobe, so probe() reads what `ffmpeg -i` prints.
"""

import argparse
import hashlib
import posixpath
import re
import subprocess
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path

import imageio_ffmpeg
from defusedxml import ElementTree
from PIL import Image, ImageDraw, ImageFont

from .paths import BUILD, CACHE, ROOT, WORK

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
CATALOG = ROOT / "catalog.yaml"
ENCODER = "x264-crf20-v1"  # part of the cache key: change it when the settings below change
MAX_WIDTH = 1920

REL = "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
MOVIE_RELS = ("/relationships/video", "/relationships/media")


# -- finding movies in the old decks ----------------------------------------


@dataclass
class Item:
    deck: str  # catalog id
    slide: int  # 1-based, presentation order (as in slide-index.tsv)
    which: int  # 0-based position on the slide
    kind: str  # "movie" or "gif"
    part: str  # zip member name, or the link target if external
    size: int
    external: bool = False


def catalog():
    """{id: path} of every deck in catalog.yaml."""
    entries, current = {}, None
    for line in CATALOG.read_text(encoding="utf-8").splitlines():
        found = re.match(r"^- id:\s*(\S+)", line)
        if found:
            current = found.group(1)
            continue
        found = re.match(r"^\s+path:\s*(.+?)\s*$", line)
        if found and current:
            if found.group(1).lower().endswith(".pptx"):
                entries[current] = ROOT / found.group(1)
            current = None
    return entries


def _deck_path(deck_id):
    decks = catalog()
    if deck_id not in decks:
        raise KeyError(f"No deck {deck_id!r} in catalog.yaml. Decks: {', '.join(decks)}")
    return decks[deck_id]


def _slide_parts(z):
    """Slide part names in presentation order."""
    pres = ElementTree.fromstring(z.read("ppt/presentation.xml"))
    rels = ElementTree.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
    target = {r.get("Id"): r.get("Target") for r in rels.iter(REL)}
    order = pres.find(f"{{{P_NS}}}sldIdLst")
    return [posixpath.normpath(posixpath.join("ppt", target[s.get(f"{{{R_NS}}}id")])) for s in order]


def scan(deck_id):
    """Every movie and GIF in one deck, slide by slide, in the order they appear on the slide."""
    items = []
    with zipfile.ZipFile(_deck_path(deck_id)) as z:
        names = set(z.namelist())
        for number, part in enumerate(_slide_parts(z), start=1):
            rels_name = posixpath.join(posixpath.dirname(part), "_rels", posixpath.basename(part) + ".rels")
            if rels_name not in names:
                continue
            rels = {}
            for rel in ElementTree.fromstring(z.read(rels_name)).iter(REL):
                kind = None
                if rel.get("Type").endswith(MOVIE_RELS):
                    kind = "movie"
                elif rel.get("Type").endswith("/relationships/image") and rel.get("Target").lower().endswith(".gif"):
                    kind = "gif"
                if kind:
                    rels[rel.get("Id")] = (kind, rel.get("Target"), rel.get("TargetMode") == "External")
            # Order by first reference in the slide XML; a movie has two relationships to one part.
            xml = z.read(part).decode("utf-8", "replace")
            seen, which = set(), 0
            for rel_id in re.findall(r'r:(?:embed|link)="([^"]+)"', xml):
                if rel_id not in rels:
                    continue
                kind, target, external = rels[rel_id]
                member = target if external else posixpath.normpath(posixpath.join(posixpath.dirname(part), target))
                if member in seen:
                    continue
                seen.add(member)
                size = 0 if external or member not in names else z.getinfo(member).file_size
                items.append(Item(deck_id, number, which, kind, member, size, external))
                which += 1
    return items


def from_deck(deck_id, slide, which=0, folder=None) -> Path:
    """Copy one movie or GIF out of a catalogued deck (read-only) and return its path."""
    found = [item for item in scan(deck_id) if item.slide == slide]
    if not found:
        raise LookupError(f"{deck_id} slide {slide} has no movie or GIF")
    if which >= len(found):
        raise LookupError(f"{deck_id} slide {slide} has {len(found)} movie(s)/GIF(s); which={which} is out of range")
    item = found[which]
    if item.external:
        raise LookupError(f"{deck_id} slide {slide}: the movie is only linked, not embedded: {item.part}")
    folder = Path(folder) if folder else CACHE / "media" / "source"
    out = folder / f"{deck_id}-s{slide:02d}-{which}{Path(item.part).suffix.lower()}"
    if not out.exists() or out.stat().st_size != item.size:
        out.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(_deck_path(deck_id)) as z:
            out.write_bytes(z.read(item.part))
    return out


# -- what a movie is -----------------------------------------------------------


def probe(path) -> dict:
    """Container, codecs, size and duration, from what `ffmpeg -i` prints."""
    text = subprocess.run([FFMPEG, "-hide_banner", "-i", str(path)], capture_output=True, text=True, timeout=120).stderr
    info = {"path": Path(path), "format": "", "brand": "", "duration": None, "video": None, "audio": None}
    found = re.search(r"Input #0, (.+?), from '", text)
    if found:
        info["format"] = found.group(1)
    found = re.search(r"major_brand\s*:\s*(\S+)", text)
    if found:
        info["brand"] = found.group(1)
    found = re.search(r"Duration: (\d+):(\d+):([\d.]+)", text)
    if found:
        hours, minutes, seconds = found.groups()
        info["duration"] = int(hours) * 3600 + int(minutes) * 60 + float(seconds)
    video = re.search(r"Stream #0:\d+.*?: Video: (.+)", text)
    if video:
        line = video.group(1)
        dims = re.search(r"\b(\d{2,5})x(\d{2,5})\b", line)
        sar = re.search(r"SAR (\d+):(\d+)", line)
        fps = re.search(r"([\d.]+) fps", line) or re.search(r"([\d.]+) tbr", line)
        fourcc = re.search(r"\((\w+) / 0x", line)
        pix = re.search(r", ((?:yuv|yuvj|rgb|bgr|argb|rgba|bgra|abgr|gbr|gray|pal|nv|ya)\w*)", line)
        info["video"] = {
            "codec": re.match(r"(\w+)", line).group(1),
            "fourcc": fourcc.group(1) if fourcc else "",
            "pix_fmt": pix.group(1) if pix else "",
            "width": int(dims.group(1)) if dims else 0,
            "height": int(dims.group(2)) if dims else 0,
            "sar": (int(sar.group(1)) / int(sar.group(2))) if sar and int(sar.group(2)) and int(sar.group(1)) else 1.0,
            "fps": float(fps.group(1)) if fps else None,
        }
    audio = re.search(r"Stream #0:\d+.*?: Audio: (\w+)", text)
    if audio:
        info["audio"] = audio.group(1)
    return info


def problems(info) -> list:
    """Why PowerPoint might not play this file; empty if it is an H.264/AAC MP4."""
    found = []
    video = info["video"]
    if info["path"].suffix.lower() not in (".mp4", ".m4v") or "mp4" not in info["format"] or info["brand"].startswith("qt"):
        found.append(f"container is {info['path'].suffix or '?'} ({info['format'] or 'unknown'}), not MP4")
    if not video:
        found.append("no video stream")
        return found
    if video["codec"] != "h264":
        found.append(f"video is {video['codec']} {video['fourcc']}".strip() + ", not H.264")
    if video["pix_fmt"] != "yuv420p":
        found.append(f"pixel format is {video['pix_fmt'] or 'unknown'}, not yuv420p")
    if video["width"] % 2 or video["height"] % 2:
        found.append(f"odd frame size {video['width']}x{video['height']}")
    if abs(video["sar"] - 1) > 0.01:
        found.append("pixels are not square")
    if info["audio"] not in (None, "aac"):
        found.append(f"audio is {info['audio']}, not AAC")
    return found


def describe(info) -> str:
    video = info["video"] or {}
    audio = info["audio"] or "no audio"
    duration = f"{info['duration']:.1f} s" if info["duration"] else "? s"
    return f"{video.get('codec', '?')} {video.get('width', 0)}x{video.get('height', 0)} {video.get('pix_fmt', '')}, {audio}, {duration}"


# -- converting -------------------------------------------------------------------


def _even(value):
    return max(2, int(round(value / 2)) * 2)


def _run(command, timeout=900):
    result = subprocess.run([str(c) for c in command], capture_output=True, text=True, timeout=timeout)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {' '.join(map(str, command))}\n{result.stderr[-1500:]}")


def prepare(source, max_width=MAX_WIDTH, background="FFFFFF") -> Path:
    """An H.264/AAC MP4 of the source, ready to embed. Cached under build/cache/media.

    A file that is already H.264/AAC MP4 is only re-packed (no quality loss), with the
    index moved to the front. Anything else is re-encoded with libx264 at CRF 20, scaled
    down to `max_width` if wider, with square pixels and even dimensions. Transparent
    frames (GIFs) are flattened onto `background`.
    """
    source = Path(source)
    digest = hashlib.sha1(source.read_bytes()).hexdigest()[:12]
    key = hashlib.sha1(f"{digest}:{ENCODER}:{max_width}:{background}".encode()).hexdigest()[:12]
    out = CACHE / "media" / f"{source.stem}-{key}.mp4"
    if out.exists():
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    partial = out.with_suffix(".partial.mp4")
    info = probe(source)
    video = info["video"]
    if not video or not video["width"]:
        raise RuntimeError(f"ffmpeg finds no video in {source}")
    head = [FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", source]
    if not problems(info):
        _run(head + ["-map", "0:v:0", "-map", "0:a:0?", "-c", "copy", "-movflags", "+faststart", partial])
    else:
        display_w = video["width"] * video["sar"]
        scale = min(1.0, max_width / display_w)
        width, height = _even(display_w * scale), _even(video["height"] * scale)
        transparent = video["codec"] == "gif" or video["pix_fmt"].startswith(("rgba", "argb", "bgra", "abgr", "ya", "pal"))
        if transparent:
            rate = video["fps"] if video["fps"] and 1 <= video["fps"] <= 60 else 30
            graph = (
                f"color=c=0x{background}:s={width}x{height}:r={rate:g}[bg];"
                f"[0:v]scale={width}:{height}:flags=lanczos,format=rgba[fg];"
                "[bg][fg]overlay=shortest=1,setsar=1,format=yuv420p[v]"
            )
            picture = ["-filter_complex", graph, "-map", "[v]"]
        else:
            picture = ["-vf", f"scale={width}:{height}:flags=lanczos,setsar=1,format=yuv420p", "-map", "0:v:0"]
        sound = ["-map", "0:a:0", "-c:a", "aac", "-b:a", "160k", "-ac", "2"] if info["audio"] else ["-an"]
        encode = ["-c:v", "libx264", "-preset", "slow", "-crf", "20", "-profile:v", "high", "-threads", "4", "-movflags", "+faststart"]
        _run(head + picture + sound + encode + [partial])
    partial.replace(out)
    left = problems(probe(out))
    if left:
        raise RuntimeError(f"converted {source.name} but it is still not ready for PowerPoint: {'; '.join(left)}")
    return out


def poster(movie, at=0.0) -> Path:
    """The frame at `at` seconds, as a PNG: shown before the movie plays, and in the render."""
    movie = Path(movie)
    out = CACHE / "media" / f"{movie.stem}-poster-{at:g}s.png"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        _run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{at}", "-i", movie, "-frames:v", "1", "-update", "1", out])
        if not out.exists():
            raise RuntimeError(f"no frame at {at} s in {movie.name}")
    return out


def frames(movie, count=6, width=520, out=None) -> Path:
    """`count` frames spread across the movie on one labelled image."""
    movie = Path(movie)
    info = probe(movie)
    duration = info["duration"] or 0.0
    times = [duration * (i + 0.5) / count for i in range(count)] if duration else [0.0]
    work = WORK / "frames" / movie.stem
    work.mkdir(parents=True, exist_ok=True)
    tiles = []
    for index, time in enumerate(times):
        still = work / f"f{index}.png"
        _run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{time:.3f}", "-i", movie,
              "-frames:v", "1", "-update", "1", "-vf", f"scale={width}:-2", still])
        if still.exists():
            with Image.open(still) as im:
                tiles.append((time, im.convert("RGB")))
    if not tiles:
        raise RuntimeError(f"could not read any frame of {movie}")
    cols = min(3, len(tiles))
    rows = (len(tiles) + cols - 1) // cols
    label_h, gap = 30, 10
    tile_h = max(im.height for _, im in tiles)
    sheet = Image.new("RGB", (cols * width + (cols + 1) * gap, rows * (tile_h + label_h) + (rows + 1) * gap + 40), "white")
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 20)
    except OSError:
        font = ImageFont.load_default()
    draw.text((gap, 10), f"{movie.name}: {describe(info)}", fill="black", font=font)
    for index, (time, im) in enumerate(tiles):
        x = gap + (index % cols) * (width + gap)
        y = 40 + gap + (index // cols) * (tile_h + label_h + gap)
        sheet.paste(im, (x, y))
        draw.text((x, y + im.height + 4), f"t = {time:.1f} s", fill="black", font=font)
    out = Path(out) if out else BUILD / "media" / f"{movie.stem}-frames.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    return out


# -- command line ---------------------------------------------------------------------


def _list(ids, with_probe):
    decks = catalog()
    for deck_id in ids or decks:
        try:
            items = scan(deck_id)
        except (FileNotFoundError, KeyError, zipfile.BadZipFile) as error:
            print(f"{deck_id}: cannot read ({error})")
            continue
        for item in items:
            where = "linked, not embedded" if item.external else f"{item.size / 1e6:.1f} MB"
            line = f"{item.deck}\tslide {item.slide}\twhich {item.which}\t{item.kind}\t{Path(item.part).name}\t{where}"
            if with_probe and not item.external:
                copy = from_deck(item.deck, item.slide, item.which, folder=WORK / "media-probe")
                info = probe(copy)
                copy.unlink()
                issues = problems(info)
                line += f"\t{describe(info)}\t" + ("ready" if not issues else "convert: " + "; ".join(issues))
            print(line)


def main():
    parser = argparse.ArgumentParser(description="Movies in the old decks: list them, or show their frames.")
    sub = parser.add_subparsers(dest="command", required=True)
    listing = sub.add_parser("list", help="every movie and GIF in the catalogued decks")
    listing.add_argument("ids", nargs="*", help="catalog ids (default: all decks)")
    listing.add_argument("--probe", action="store_true", help="also show codecs and whether conversion is needed")
    sheet = sub.add_parser("frames", help="frames across a movie on one image")
    sheet.add_argument("source", help="a catalog id, or a movie file")
    sheet.add_argument("slide", nargs="?", type=int)
    sheet.add_argument("--which", type=int, default=0)
    sheet.add_argument("--count", type=int, default=6)
    args = parser.parse_args()
    if args.command == "list":
        _list(args.ids, args.probe)
    else:
        source = from_deck(args.source, args.slide, args.which) if args.slide else Path(args.source)
        print(frames(source, count=args.count))


if __name__ == "__main__":
    sys.exit(main())
