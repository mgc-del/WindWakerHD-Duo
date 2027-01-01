#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
dir=$(mktemp -d "$PWD/dist/release.XXXXXX")
app="$dir/Duo Builder.app"
r="$app/Contents/Resources"
mkdir -p "$app/Contents/MacOS" "$r/builder" "$dir/AppIcon.iconset"
cp Icon.png duo.patch prepare.sh build.sh LICENSE CREDITS.md "$r/"
cp builder/{mac,validate}.py "$r/builder/"
for size in 16 32 128 256 512; do
    for scale in 1 2; do
        suffix=''
        if [[ $scale == 2 ]]; then suffix=@2x; fi
        sips -z $((size*scale)) $((size*scale)) Icon.png --out "$dir/AppIcon.iconset/icon_${size}x${size}$suffix.png" >/dev/null
    done
done
iconutil -c icns "$dir/AppIcon.iconset" -o "$r/AppIcon.icns"
cat > "$app/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0"><dict>
<key>CFBundlePackageType</key><string>APPL</string>
<key>CFBundleIdentifier</key><string>org.duoports.windwakerbuilder</string>
<key>CFBundleExecutable</key><string>DuoBuilder</string>
<key>CFBundleName</key><string>Duo Builder</string>
<key>CFBundleIconFile</key><string>AppIcon</string>
<key>CFBundleVersion</key><string>3</string>
<key>CFBundleShortVersionString</key><string>0.1.0</string>
<key>LSMinimumSystemVersion</key><string>13.0</string>
<key>NSHighResolutionCapable</key><true/>
</dict></plist>
PLIST
for arch in arm64 x86_64; do
    xcrun swiftc -O -parse-as-library -target "$arch-apple-macos13.0" -module-cache-path "$dir/cache" builder/App.swift -o "$dir/$arch"
done
lipo -create "$dir/arm64" "$dir/x86_64" -output "$app/Contents/MacOS/DuoBuilder"
codesign --force --sign - --timestamp=none "$app"
codesign --verify --deep --strict "$app"
(cd "$dir"; COPYFILE_DISABLE=1 zip -qr DuoBuilder-macOS.zip "Duo Builder.app"; shasum -a 256 DuoBuilder-macOS.zip > SHA256SUMS.txt)
echo "$dir"
