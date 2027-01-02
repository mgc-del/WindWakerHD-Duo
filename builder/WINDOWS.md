# Windows builder · experimental

This preview targets 64-bit Windows PCs. The backend produced an iPhone ARM64 executable on macOS using Zig Clang and LLVM LLD. The Windows launcher, signing on Windows and gameplay with this output are untested. Use a separate test installation and back up saves first.

## One-time setup

- Install Python 3.12 or newer with the Python launcher, pip and Tk, [Git for Windows](https://git-scm.com/download/win), and [Rust stable](https://rustup.rs/) for its bundled rust-lld. If you already have LLVM with ld64.lld on PATH, Rust is optional.
- Install Zig 0.14.1. Either add the official Zig 0.14.1 folder to PATH or run `py -3 -m pip install ziglang==0.14.1`. Keep its lib folder with the executable.
- Extract the **Windows preview ZIP** from [the builder release](https://github.com/mgc-del/WindWakerHD-Duo/releases/tag/v0.1.0-beta.5) to a short local path. Allow 5 GB free plus room for the output. The GitHub source ZIP lacks the prebuilt engine folder.

## Build

1. Double-click **Launch.cmd**. Choose lightweight output if you plan to transfer the game folder separately.
2. Click **Choose game and build**. Select your own extracted USA game folder containing `code/cking.rpx`, `content` and `meta/meta.xml`. Disc images are supported by the Mac version only.
3. Pick an output folder outside the game. Keep both windows open. The builder fetches pinned public tools and touch resources from GitHub. It recompiles and links locally. The IPA appears in a fresh subfolder.
4. Sign the unsigned IPA using your own sideloading setup. For lightweight builds, copy the extracted game into Documents/game so that Documents/game/code/cking.rpx exists. Signing tools may change bundle IDs and entitlements. Memory limits can affect launch.

Keep your IPA and logs private. Never upload a dump, keys, generated code or build products in an issue. Report the last successful build step and any redacted error.

## What is included

The engine objects come from the Duo-patched [upstream source](https://github.com/cheemu21/kid-with-sister-hd-ios-port/tree/d2f72324a8f5ec445aaebfb45d563a3edc6f9d75). They were compiled on macOS without a game. The small .tbd files list system imports observed in the shell build. The app template contains icons and metadata. No Apple SDK, game functions generated from a dump, disc contents or signing identity are bundled.

The [builder source and patch](https://github.com/mgc-del/WindWakerHD-Duo/tree/v0.1.0-beta.5) include the engine build script. On a Mac, run `bash builder/cross/make-kit.sh` and pass the parent of the resulting engine directory to `python3 builder/cross/package.py local/engine.XXXXXX DuoBuilder-Windows-preview.zip`. See CREDITS.md and the included licenses. Metal-cpp copyright 2020–2024 Apple Inc.
