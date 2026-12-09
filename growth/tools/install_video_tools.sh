#!/usr/bin/env bash
# Installs the reviewed video tools, pinned to the commits that were checked on 9 Dec 2026.
# Upgrade only after reviewing a new version: change the SHA here.
set -e
T=${TOOLS_DIR:-$HOME/tools}; mkdir -p "$T"
get() { # name repo sha
  [ -d "$T/$1/.git" ] && return 0
  git init -q "$T/$1"; git -C "$T/$1" fetch -q --depth 1 "https://github.com/$2.git" "$3"; git -C "$T/$1" checkout -q FETCH_HEAD
}
get ffmpeg-skill  kajisho5/ffmpeg-skill     f282621d55f25e8ded02afb369e7b996918b6854   # final checks: loudness, true peak, platform specs
get earshot       Leonxlnx/earshot          7a7f7c5c70d4a763a1eca4b3666af7c77e313f97   # real sound effects (no music)
get motionmaxxing Tejashmakwana/motionmaxxing 8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c # motion-design rules + look/lint checks
get cinecode      sarpstar/cinecode         610a8504f8348475ba788082deb576d3ea28348b   # coded-film kit (use scripts directly; do not enable its hooks here)
python3 -c "import earshot" 2>/dev/null || pip install --break-system-packages -q "$T/earshot"
echo "Ready in $T. Use:"
echo "  earshot make \"fast whoosh transition\" -o whoosh.wav"
echo "  python3 $T/ffmpeg-skill/scripts/check.py VIDEO --platform instagram|tiktok|shorts"
echo "  python3 $T/ffmpeg-skill/scripts/loudness.py VIDEO -o OUT --target -14 --tp -1"
