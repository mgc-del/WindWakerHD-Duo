#!/bin/bash
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
dest=${1:-"$root/local/source"}
if [[ -e "$dest" || -L "$dest" ]]; then
  echo "Destination already exists. Choose a new folder to protect your work." >&2
  exit 2
fi
mkdir -p "$dest"
cd "$dest"
git init -q
git remote add origin https://github.com/cheemu21/kid-with-sister-hd-ios-port.git
git fetch --depth=1 origin d2f72324a8f5ec445aaebfb45d563a3edc6f9d75
git -c advice.detachedHead=false checkout --detach FETCH_HEAD
test "$(git rev-parse HEAD)" = "d2f72324a8f5ec445aaebfb45d563a3edc6f9d75"
git apply --check "$root/duo.patch"
git apply "$root/duo.patch"
cp "$root/Icon.png" runtime/src/ios/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png
printf 'Patched source ready in %s\n' "$PWD"
