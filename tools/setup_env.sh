#!/usr/bin/env bash
# Install the deck toolchain into one prefix outside Lustre. Safe to rerun:
# each component is skipped when it is already in place.
#
#   bash tools/setup_env.sh          install whatever is missing, then self-test
#   bash tools/setup_env.sh --test   self-test only
#
# Prefix: $DEFENSE_DECK_PREFIX, default ~/.local/share/defense-deck
#   venv/         Python 3.12 with deck/requirements.txt (ffmpeg comes with imageio-ffmpeg)
#   libreoffice/  LibreOffice, unpacked from The Document Foundation's .deb tarball
#   fonts/        Gelasio (metric-compatible with Georgia) and fonts.conf
#   bin/          soffice wrapper, pandoc
# To remove the toolchain, delete that one folder.
#
# Needs no root. Needs uv, curl, dpkg-deb, fontconfig and outbound internet.
set -euo pipefail

PREFIX="${DEFENSE_DECK_PREFIX:-$HOME/.local/share/defense-deck}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TEMPLATE="$ROOT/smu-rules/SMU-2025-Template.pptx"

# LibreOffice: checked against the .sha256 file published next to the tarball.
LO_VERSION="${LO_VERSION:-26.8.3}"
LO_TARBALL="LibreOffice_${LO_VERSION}_Linux_x86-64_deb.tar.gz"
LO_URL="https://download.documentfoundation.org/libreoffice/stable/$LO_VERSION/deb/x86_64/$LO_TARBALL"

# Gelasio: SIL Open Font License, from the designer's repository.
GELASIO_BASE="https://raw.githubusercontent.com/SorkinType/Gelasio/main"
GELASIO_FILES="Gelasio-Regular.ttf Gelasio-Italic.ttf Gelasio-Bold.ttf Gelasio-BoldItalic.ttf"

# pandoc: its GitHub release publishes no checksum, so the one below is the hash of
# the tarball as first downloaded on 2026-11-29. A mismatch stops the install.
PANDOC_VERSION="3.14"
PANDOC_SHA256="c5f4720cdefb3f7bdc5d07202ef579feef0d1370773c873804dd8fdaa8c4f1b8"

say() { printf '\n== %s\n' "$*"; }
fetch() { curl -fL --retry 3 --connect-timeout 30 -sS -o "$2" "$1"; }
lo_bin() { ls "$PREFIX"/libreoffice/opt/libreoffice*/program/soffice 2>/dev/null | head -1; }

self_test() {
    say "Self-test"
    local work
    work="$(mktemp -d "/tmp/$USER-defense-selftest.XXXXXX")"
    "$PREFIX/venv/bin/python" -c "import pptx, pymupdf, lxml, defusedxml, PIL; print('python-pptx', pptx.__version__, '| pymupdf', pymupdf.__version__)"
    "$PREFIX/venv/bin/python" -c "
import subprocess, imageio_ffmpeg
exe = imageio_ffmpeg.get_ffmpeg_exe()
encoders = subprocess.run([exe, '-hide_banner', '-encoders'], capture_output=True, text=True).stdout
missing = [name for name in ('libx264', 'aac') if f' {name} ' not in encoders]
assert not missing, f'ffmpeg lacks the encoders {missing}'
print('ffmpeg', subprocess.run([exe, '-version'], capture_output=True, text=True).stdout.split()[2], 'with libx264 and aac')"
    "$PREFIX/bin/soffice" --version
    "$PREFIX/bin/pandoc" --version | head -1
    FONTCONFIG_FILE="$PREFIX/fonts/fonts.conf" fc-match Georgia
    FONTCONFIG_FILE="$PREFIX/fonts/fonts.conf" fc-match Arial
    cp "$TEMPLATE" "$work/template.pptx"
    "$PREFIX/bin/soffice" --headless --convert-to pdf --outdir "$work" "$work/template.pptx" >/dev/null
    [ -s "$work/template.pdf" ] || { echo "FAIL: LibreOffice produced no PDF"; return 1; }
    "$PREFIX/venv/bin/python" -c "
import sys, pymupdf
doc = pymupdf.open(sys.argv[1])
print(f'template -> PDF: {doc.page_count} pages')" "$work/template.pdf"
    echo "Self-test passed. Scratch files are in $work"
}

if [ "${1:-}" = "--test" ]; then
    self_test
    exit 0
fi

mkdir -p "$PREFIX/bin" "$PREFIX/fonts" "$PREFIX/downloads"
dl="$PREFIX/downloads"

say "Python environment"
if [ ! -x "$PREFIX/venv/bin/python" ]; then
    uv venv --python 3.12 "$PREFIX/venv"
fi
uv pip install --quiet --python "$PREFIX/venv/bin/python" -r "$ROOT/deck/requirements.txt"
echo "ok: $PREFIX/venv"

say "LibreOffice $LO_VERSION"
if [ -z "$(lo_bin)" ]; then
    if [ -e "$PREFIX/libreoffice" ] || [ -e "$dl/lo-debs" ]; then
        echo "FAIL: $PREFIX/libreoffice or $dl/lo-debs exists but holds no soffice. Remove them by hand and rerun."
        exit 1
    fi
    fetch "$LO_URL" "$dl/$LO_TARBALL"
    fetch "$LO_URL.sha256" "$dl/$LO_TARBALL.sha256"
    (cd "$dl" && sha256sum -c "$LO_TARBALL.sha256")
    mkdir -p "$dl/lo-debs" "$PREFIX/libreoffice"
    tar -xzf "$dl/$LO_TARBALL" -C "$dl/lo-debs"
    for deb in "$dl"/lo-debs/*/DEBS/*.deb; do
        case "$deb" in *desktop-integration*|*debian-menus*) continue ;; esac
        dpkg-deb -x "$deb" "$PREFIX/libreoffice"
    done
    echo "Unpacked. The downloaded packages in $dl can be deleted."
fi
missing="$(ldd "$(dirname "$(lo_bin)")/soffice.bin" | grep 'not found' || true)"
[ -z "$missing" ] || { echo "FAIL: LibreOffice is missing shared libraries:"; echo "$missing"; exit 1; }
echo "ok: $(lo_bin)"

say "Fonts"
for f in $GELASIO_FILES; do
    [ -s "$PREFIX/fonts/$f" ] || fetch "$GELASIO_BASE/fonts/ttf/$f" "$PREFIX/fonts/$f"
done
[ -s "$PREFIX/fonts/OFL-Gelasio.txt" ] || fetch "$GELASIO_BASE/OFL.txt" "$PREFIX/fonts/OFL-Gelasio.txt"
cat > "$PREFIX/fonts/fonts.conf" <<EOF
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<!-- Used only by the deck toolchain, through FONTCONFIG_FILE in bin/soffice. -->
<fontconfig>
  <include ignore_missing="yes">/etc/fonts/fonts.conf</include>
  <dir>$PREFIX/fonts</dir>
  <cachedir>$PREFIX/fonts/cache</cachedir>
  <alias binding="same">
    <family>Georgia</family>
    <prefer><family>Gelasio</family></prefer>
  </alias>
</fontconfig>
EOF
FONTCONFIG_FILE="$PREFIX/fonts/fonts.conf" fc-cache -f "$PREFIX/fonts"
echo "ok: $PREFIX/fonts"

say "pandoc $PANDOC_VERSION"
if [ ! -x "$PREFIX/bin/pandoc" ]; then
    fetch "https://github.com/jgm/pandoc/releases/download/$PANDOC_VERSION/pandoc-$PANDOC_VERSION-linux-amd64.tar.gz" "$dl/pandoc.tar.gz"
    echo "$PANDOC_SHA256  $dl/pandoc.tar.gz" | sha256sum -c -
    tar -xzf "$dl/pandoc.tar.gz" -C "$dl"
    cp "$dl/pandoc-$PANDOC_VERSION/bin/pandoc" "$PREFIX/bin/pandoc"
fi
echo "ok: $PREFIX/bin/pandoc"

say "soffice wrapper"
cat > "$PREFIX/bin/soffice" <<EOF
#!/usr/bin/env bash
# LibreOffice for the deck toolchain: private fonts, a profile on local disk, a timeout.
export FONTCONFIG_FILE="$PREFIX/fonts/fonts.conf"
profile="\${DEFENSE_LO_PROFILE:-/tmp/\$USER-defense-lo-profile}"
exec timeout "\${DEFENSE_LO_TIMEOUT:-180}" "$(lo_bin)" \\
    "-env:UserInstallation=file://\$profile" --norestore "\$@"
EOF
chmod +x "$PREFIX/bin/soffice"
echo "ok: $PREFIX/bin/soffice"

self_test
