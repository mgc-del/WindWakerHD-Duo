#!/bin/bash
# Maintainer only. Build runtime objects without a dump, recompiled functions or SDK headers.
set -euo pipefail
cd "$(dirname "$0")/../.."
mkdir -p local
root=$(mktemp -d "$PWD/local/engine.XXXXXX")
src="$root/source"
bash prepare.sh "$src"
# Compile the normal iOS entry point but retain stub functions for link inspection only.
sed -i '' '/set_property(SOURCE runtime\/src\/ios\/ios_app.mm .*WWHD_NO_GAME=1)/d' "$src/CMakeLists.txt"
cmake -S "$src" -B "$root/runtime" -G 'Unix Makefiles' -DCMAKE_SYSTEM_NAME=iOS -DCMAKE_OSX_SYSROOT=iphoneos -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_OSX_DEPLOYMENT_TARGET=16.0 -DCMAKE_BUILD_TYPE=Release -DWWHD_IOS_NO_GAME=ON -DWWHD_BUNDLE_ID=org.duoports.windwakerhd
cmake --build "$root/runtime" --target wwhd --parallel 4
python3 builder/cross/export.py "$root/runtime" "$root/engine"
echo "$root/engine"
