#!/bin/bash
set -euo pipefail
umask 077
root="$(cd "$(dirname "$0")" && pwd)"
extra=()
if [[ $# == 3 && "$3" == --light ]]; then extra=(--no-content); set -- "$1" "$2"; fi
case "${1:-}" in
  --check) [[ $# == 1 ]] || exit 2 ;;
  --game) [[ $# == 2 && -s "$2/code/cking.rpx" && -d "$2/content" && -d "$2/meta" ]] || {
    echo "Select an extracted USA game folder with code/cking.rpx, content and meta." >&2; exit 2; } ;;
  --image) [[ $# == 2 && -s "$2" ]] || { echo "Missing disc image" >&2; exit 2; }
    case "$2" in *.wux|*.wud|*.WUX|*.WUD) ;; *) echo "Expected a WUX or WUD image" >&2; exit 2;; esac
    python3 -c 'import Crypto.Cipher.AES' || { echo "Install pycryptodome in your Python environment." >&2; exit 2; } ;;
  *) echo 'Usage: bash build.sh --check | --game FOLDER [--light] | --image FILE [--light]' >&2; exit 2 ;;
esac
for tool in git cmake python3 xcrun make; do command -v "$tool" >/dev/null || { echo "Missing $tool" >&2; exit 1; }; done
xcrun --sdk iphoneos --show-sdk-path >/dev/null
runs="${DUO_RUNS:-$root/local}"
mkdir -p "$runs"
work="$(mktemp -d "$runs/run.XXXXXX")"
bash "$root/prepare.sh" "$work/source"
src="$work/source"
if [[ $1 == --check ]]; then
  xcrun --sdk macosx clang++ -std=c++17 -framework CoreGraphics "$src/Testing/geometry.cpp" -o "$work/geometry"
  "$work/geometry"
  xcrun --sdk macosx clang++ -std=c++17 "$src/Testing/room_transition.cpp" -o "$work/room-test"
  "$work/room-test"
  cmake -S "$src" -B "$work/shell" -G 'Unix Makefiles' -DCMAKE_SYSTEM_NAME=iOS -DCMAKE_OSX_SYSROOT=iphoneos -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_DEPLOYMENT_TARGET=16.0 -DCMAKE_BUILD_TYPE=Release -DWWHD_IOS_NO_GAME=ON
  cmake --build "$work/shell" --target wwhd --parallel 4
  echo 'Shell check passed. No game or distributable app was built.'
else
  game="$2"
  if [[ $1 == --image ]]; then
    echo "== extracting disc"
    game="$work/extracted"
    python3 "$src/tools/wudextract.py" "$2" extract "$game"
  fi
  python3 "$root/builder/validate.py" "$game"
  bash "$src/tools/ios/build-ipa.sh" --game "$game" ${extra[@]+"${extra[@]}"} --bundle-id org.duoports.windwakerhd -o "$work/Personal.ipa"
  printf 'Private build only. Do not upload or share %s\n' "$work/Personal.ipa"
fi
