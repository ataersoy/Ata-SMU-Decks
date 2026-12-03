#!/usr/bin/env bash
# Install the deck toolchain into one folder. Safe to rerun: each part is skipped when it is in place.
#
#   bash tools/setup_env.sh          install whatever is missing, then self-test
#   bash tools/setup_env.sh --test   self-test only
#
# Folder: $SMU_DECK_PREFIX, default ~/.local/share/smu-deck (about 2 GB)
#   venv/         Python 3.12 with deck/requirements.txt (ffmpeg comes with imageio-ffmpeg)
#   libreoffice/  LibreOffice, unpacked from The Document Foundation's .deb tarball
#   texlive/      a small TeX Live, only if no LaTeX on this machine can typeset the equations
#   fonts/        Gelasio (metric-compatible with Georgia) and fonts.conf
#   bin/          soffice wrapper, pandoc, and uv if the machine has none
# To remove the toolchain, delete that one folder.
#
# Runs on 64-bit Intel/AMD Linux, without root. Needs internet and a few system packages;
# if one is missing, the script stops and prints the command that installs it.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export SMU_DECK_PREFIX="${SMU_DECK_PREFIX:-$HOME/.local/share/smu-deck}"
PREFIX="$SMU_DECK_PREFIX"
PYTHON="$PREFIX/venv/bin/python"
dl="$PREFIX/downloads"

APT="curl ca-certificates make perl xz-utils fontconfig libx11-6 libx11-xcb1 libxext6 libxrender1 libxinerama1 libxcb1 libcairo2 libcups2 libdbus-1-3 libglib2.0-0 libnss3"
DNF="ca-certificates make perl xz fontconfig libX11 libX11-xcb libXext libXrender libXinerama libxcb cairo cups-libs dbus-libs glib2 nss"

# Every download is pinned and checked against a hash, except TeX Live, whose installer checks its own packages.
UV_VERSION="0.11.17"
UV_SHA256="0017ccecaeb4d431d7f93b583ebff0c5c38e00eb734fcf13d05f72ca419125fe"
PANDOC_VERSION="3.14"
PANDOC_SHA256="c5f4720cdefb3f7bdc5d07202ef579feef0d1370773c873804dd8fdaa8c4f1b8"
# LibreOffice's "stable" folder keeps only the newest releases. The archive keeps the same file
# for good, under the full build number.
LO_VERSION="26.8.3"
LO_BUILD="26.8.3.1"
LO_SHA256="e7cd3538e85818ff9dd9bb65386769fde927011242aace5a144989f4000dcabf"
LO_URLS="https://download.documentfoundation.org/libreoffice/stable/$LO_VERSION/deb/x86_64/LibreOffice_${LO_VERSION}_Linux_x86-64_deb.tar.gz
https://downloadarchive.documentfoundation.org/libreoffice/old/$LO_BUILD/deb/x86_64/LibreOffice_${LO_BUILD}_Linux_x86-64_deb.tar.gz"
# What deckbuild/equations.py loads; tlmgr adds what these need.
TEX_PACKAGES="latex-bin standalone amsmath amsfonts tools newtx xcolor xkeyval etoolbox iftex graphics oberdiek
    xpatch fontaxes xstring carlisle kastrup l3packages"
# The first address redirects to a nearby mirror, which is sometimes out of order; then the fixed ones are tried.
TEX_MIRRORS="https://mirror.ctan.org https://mirrors.ibiblio.org/pub/mirrors/CTAN https://mirrors.mit.edu/CTAN"

say() { printf '\n== %s\n' "$*"; }
fail() { printf 'FAIL: %s\n' "$*" >&2; exit 1; }
fetch() { curl -fL --retry 3 --connect-timeout 30 -sS -o "$2" "$1"; }
verify() { echo "$1  $2" | sha256sum -c --quiet - || fail "$2 is not the file this script was tested with"; }
lo_bin() { ls "$PREFIX"/libreoffice/opt/libreoffice*/program/soffice 2>/dev/null | head -1 || true; }
need_packages() {
    printf '  Debian, Ubuntu:    sudo apt install %s\n  Red Hat, Rocky:    sudo dnf install %s\n' "$APT" "$DNF" >&2
    fail "$1. Install the packages above (or ask an administrator to) and rerun."
}

self_test() {
    say "Self-test: build, render and check a small deck"
    [ -x "$PYTHON" ] || fail "no toolchain in $PREFIX. Run: bash tools/setup_env.sh"
    (cd "$ROOT/deck" && "$PYTHON" -m deckbuild.selftest)
}

if [ "${1:-}" = "--test" ]; then
    self_test
    exit 0
fi

say "This machine"
[ "$(uname -s)-$(uname -m)" = "Linux-x86_64" ] || fail "this script supports only 64-bit Intel/AMD Linux, not $(uname -s) on $(uname -m)"
[ -s "$ROOT/smu-rules/SMU-2025-Template.pptx" ] || fail "smu-rules/SMU-2025-Template.pptx is missing from this copy of the repository"
missing=""
for command in curl make perl xz tar gzip sha256sum timeout ldd fc-cache fc-match; do
    command -v "$command" >/dev/null || missing="$missing $command"
done
[ -z "$missing" ] || need_packages "missing commands:$missing"
mkdir -p "$PREFIX/bin" "$PREFIX/fonts" "$dl"
echo "ok: the toolchain goes into $PREFIX"

say "Python environment"
uv="$(command -v uv || true)"
if [ -z "$uv" ]; then
    uv="$PREFIX/bin/uv"
    if [ ! -x "$uv" ]; then
        fetch "https://github.com/astral-sh/uv/releases/download/$UV_VERSION/uv-x86_64-unknown-linux-gnu.tar.gz" "$dl/uv.tar.gz"
        verify "$UV_SHA256" "$dl/uv.tar.gz"
        tar -xzf "$dl/uv.tar.gz" -C "$PREFIX/bin" --strip-components=1
    fi
fi
export UV_PYTHON_INSTALL_DIR="$PREFIX/python" UV_LINK_MODE=copy
[ -x "$PYTHON" ] || "$uv" venv --quiet --managed-python --python 3.12 "$PREFIX/venv"
"$uv" pip install --quiet --python "$PYTHON" -r "$ROOT/deck/requirements.txt"
echo "ok: $("$PYTHON" --version) in $PREFIX/venv"

say "LibreOffice $LO_VERSION"
if [ -z "$(lo_bin)" ]; then
    if [ -e "$PREFIX/libreoffice" ]; then
        fail "$PREFIX/libreoffice exists but holds no soffice. Remove it by hand and rerun."
    fi
    tarball="$dl/libreoffice-$LO_BUILD.tar.gz"
    for url in $LO_URLS; do
        fetch "$url" "$tarball" && break
        echo "not available: $url"
    done
    [ -s "$tarball" ] || fail "LibreOffice could not be downloaded"
    verify "$LO_SHA256" "$tarball"
    # Unpacked by Python, because dpkg-deb exists only on Debian-type systems. A .deb is an "ar"
    # archive: an 8-byte signature, then members with a 60-byte header, padded to even length.
    "$PYTHON" -I - "$tarball" "$PREFIX/libreoffice.partial" <<'PY'
import io, sys, tarfile

source, target = sys.argv[1:]
with tarfile.open(source) as outer:
    for member in outer:
        if not member.name.endswith(".deb") or "desktop-integration" in member.name or "debian-menus" in member.name:
            continue
        deb = outer.extractfile(member).read()
        assert deb[:8] == b"!<arch>\n", member.name
        at = 8
        while at < len(deb):
            name, size = deb[at:at + 16].decode().strip().rstrip("/"), int(deb[at + 48:at + 58])
            if name.startswith("data.tar"):
                with tarfile.open(fileobj=io.BytesIO(deb[at + 60:at + 60 + size])) as inner:
                    inner.extractall(target, filter="tar")
            at += 60 + size + size % 2
PY
    mv "$PREFIX/libreoffice.partial" "$PREFIX/libreoffice"
fi
missing="$(cd "$(dirname "$(lo_bin)")" && ldd soffice.bin oosplash | awk '/not found/ {print $1}' | sort -u | tr '\n' ' ')"
[ -z "$missing" ] || need_packages "LibreOffice needs these system libraries: $missing"
echo "ok: $(lo_bin)"

say "Fonts"
cp "$ROOT"/tools/fonts/* "$PREFIX/fonts/"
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
echo "ok: Georgia is drawn with $(FONTCONFIG_FILE="$PREFIX/fonts/fonts.conf" fc-match Georgia)"

say "soffice wrapper"
cat > "$PREFIX/bin/soffice" <<EOF
#!/usr/bin/env bash
# LibreOffice for the deck toolchain: private fonts, a profile on local disk, a timeout in seconds.
export FONTCONFIG_FILE="$PREFIX/fonts/fonts.conf"
profile="\${SMU_DECK_LO_PROFILE:-/tmp/\$(id -un)-smu-deck-lo-profile}"
exec timeout "\${SMU_DECK_LO_TIMEOUT:-900}" "$(lo_bin)" \\
    "-env:UserInstallation=file://\$profile" --norestore "\$@"
EOF
chmod +x "$PREFIX/bin/soffice"
version="$("$PREFIX/bin/soffice" --version)" || fail "LibreOffice does not start (message above)"
echo "ok: $version"

say "pandoc $PANDOC_VERSION"
if [ ! -x "$PREFIX/bin/pandoc" ]; then
    fetch "https://github.com/jgm/pandoc/releases/download/$PANDOC_VERSION/pandoc-$PANDOC_VERSION-linux-amd64.tar.gz" "$dl/pandoc.tar.gz"
    verify "$PANDOC_SHA256" "$dl/pandoc.tar.gz"
    tar -xzf "$dl/pandoc.tar.gz" -C "$PREFIX/bin" --strip-components=2 "pandoc-$PANDOC_VERSION/bin/pandoc"
fi
echo "ok: $PREFIX/bin/pandoc"

say "LaTeX for the equations"
# Prints where pdflatex was found if it can typeset an equation with the preamble the deck uses.
tex_works() {
    (cd "$ROOT/deck" && "$PYTHON" -m deckbuild.selftest --latex)
}
if found="$(tex_works 2>/dev/null)"; then
    echo "ok: $found"
else
    echo "No LaTeX here can typeset the equations. Installing a small TeX Live (a few minutes)."
    if [ ! -x "$PREFIX/texlive/bin/x86_64-linux/tlmgr" ]; then
        # Stay on the mirror that served the installer, because mirrors differ by some hours.
        installer=""
        for mirror in $TEX_MIRRORS; do
            installer="$(curl -fsSL --retry 3 --connect-timeout 30 -o "$dl/install-tl.tar.gz" -w '%{url_effective}' \
                "$mirror/systems/texlive/tlnet/install-tl-unx.tar.gz")" && break
            echo "not available: $mirror"
            installer=""
        done
        [ -n "$installer" ] || fail "TeX Live could not be downloaded"
        mirror="${installer%/install-tl-unx.tar.gz}"
        rm -rf "$dl/install-tl"
        mkdir "$dl/install-tl"
        tar -xzf "$dl/install-tl.tar.gz" -C "$dl/install-tl" --strip-components=1
        cat > "$dl/texlive.profile" <<EOF
selected_scheme scheme-infraonly
TEXDIR $PREFIX/texlive
TEXMFLOCAL $PREFIX/texlive/texmf-local
TEXMFSYSCONFIG $PREFIX/texlive/texmf-config
TEXMFSYSVAR $PREFIX/texlive/texmf-var
TEXMFCONFIG $PREFIX/texlive/texmf-config
TEXMFVAR $PREFIX/texlive/texmf-var
TEXMFHOME $PREFIX/texlive/texmf-home
binary_x86_64-linux 1
instopt_adjustpath 0
instopt_portable 1
tlpdbopt_install_docfiles 0
tlpdbopt_install_srcfiles 0
EOF
        perl "$dl/install-tl/install-tl" --profile "$dl/texlive.profile" --repository "$mirror" >"$dl/texlive.log" 2>&1 \
            || fail "TeX Live did not install; see $dl/texlive.log"
    fi
    # shellcheck disable=SC2086
    "$PREFIX/texlive/bin/x86_64-linux/tlmgr" install $TEX_PACKAGES >>"$dl/texlive.log" 2>&1 \
        || fail "a LaTeX package did not install; see $dl/texlive.log"
    tex_works || fail "LaTeX is installed but cannot typeset an equation (message above)"
fi

self_test
echo
echo "Done. Downloads in $dl can be deleted."
