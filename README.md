<img src="Icon.png" width="88" alt="">

# Wind Waker HD for iPhone Duo

**Unofficial · iOS 16+ · ARM64 · Builder beta 5**

Build an IPA for iOS from your own US Wii U copy of The Legend of Zelda: The Wind Waker HD. On iPhone Duo, use a dual-screen layout for the TV and GamePad or choose Wii U Pro Controller mode for full-screen gameplay. The 60 FPS option interpolates between 30 game updates per second.

[**Download Mac builder**](https://github.com/mgc-del/WindWakerHD-Duo/releases/download/v0.1.0-beta.5/DuoBuilder-macOS.zip) · [Windows preview](https://github.com/mgc-del/WindWakerHD-Duo/releases/download/v0.1.0-beta.5/DuoBuilder-Windows-preview.zip) · [Checksums](https://github.com/mgc-del/WindWakerHD-Duo/releases/download/v0.1.0-beta.5/SHA256SUMS.txt)

Your game stays on your computer. Even the lightweight IPA contains recompiled game code, so keep it private.

## [What changed in beta 5](https://github.com/mgc-del/WindWakerHD-Duo/releases/tag/v0.1.0-beta.5)

- **Controller rumble.** In Pro Controller mode, game vibration now plays through compatible controllers when iOS exposes their haptics. Support varies by controller and connection mode.
- **Cutscene flicker.** The renderer keeps drawing data available until the GPU finishes using it. During dialogue and scene changes, it can briefly hold the previous frame to avoid showing missing textures. You may still see a short pause the first time an effect appears.
- **Lower memory use.** The renderer reuses equivalent Metal shaders and pipelines and limits background compilation. This reduces memory pressure during sequences such as opening the pirate ship chest.

The 60 FPS target, graphics settings and blue sailboat icon are unchanged. Rebuild and sign your IPA to get the fixes.

**Testing on iPhone Duo.** Rumble worked on a connected controller, and the pirate ship chest opened successfully after the memory update. A replay of the Tetra conversation and Forsaken Fortress camera pan showed no repeat of the earlier flash. That replay used cached shaders. First-time scenes and the pirate room switch still need more testing.

### Fixes carried over from beta 3

- Opening **Items** in Pro Controller mode now keeps the picture steady. A hidden GamePad could briefly add black bars. Dual-screen layouts also switch framing faster.
- Entering a room for the first time should show fewer gaps in the scenery. If the room is still rendering, the TV can briefly hold the last complete frame while the game and GamePad continue running.

<p align="center">
  <a href="Gameplay.png"><img src="Gameplay.png" width="49%" alt="Landscape gameplay on the Duo"></a>
  <a href="Portrait.png"><img src="Portrait.png" width="24%" alt="Portrait dual-screen layout on the Duo"></a>
  <a href="Swapped.png"><img src="Swapped.png" width="24%" alt="Portrait with screen order reversed"></a><br>
  <a href="Inset25.png"><img src="Inset25.png" width="49%" alt="GamePad inset at 25%"></a>
  <a href="Inset60.png"><img src="Inset60.png" width="49%" alt="GamePad inset at 60%"></a>
</p>

*Duo development build. The top row shows full-screen gameplay and both portrait layouts. The bottom row compares the 25% and 60% GamePad insets.*

## Build your IPA

### Mac · recommended

1. On macOS 13 or newer, install full Xcode with iOS support, open it once and select its command line tools. Install Python 3.9+, Git and [CMake](https://cmake.org/download/) 3.20+ (CMake.app in Applications or a command line install). Allow 10 GB free for temporary files and output.
2. Unzip the Mac download and open **Duo Builder**. It is ad hoc signed and not notarized. If macOS blocks it, you can build from the reviewed source with `bash builder/package-mac.sh` and find the app under `dist/`.
3. Choose the extracted USA folder containing `code/cking.rpx`, `content` and `meta/meta.xml` (title ID `0005000010143500`). WUD/WUX input also requires pycryptodome in the Python environment used by the app and your own keys as described in the [upstream instructions](https://github.com/cheemu21/kid-with-sister-hd-ios-port/tree/d2f72324a8f5ec445aaebfb45d563a3edc6f9d75#requirements).
4. Choose the output directory and click **Build IPA**. Leave the builder open. It downloads pinned source from GitHub and builds locally. Click **Reveal** when verification finishes. Each run uses a unique output folder.

### Windows · experimental

Follow [Windows setup](builder/WINDOWS.md), then double-click **Launch.cmd** in the extracted Windows download. Choose the game and output folders. This preview uses an engine compiled without a game, Zig Clang for your game code and LLVM LLD for linking. It requires no Xcode installation on the PC. Only the backend has been tested on a Mac. The Windows UI and a Windows-hosted build remain unverified.

### Signing and saves

Sign with your own sideloading setup. Back up your saves and use a separate test installation before replacing a working app. A changed bundle ID creates a separate container. A signing tool can change memory entitlements. With **Lightweight IPA**, copy the extracted folder into the app’s Documents as `game` after installation. Check that `Documents/game/code/cking.rpx` exists. The full version includes the files.

## Mac command line alternative

Install Xcode with the iPhoneOS SDK, Git, CMake 3.20+ and Python 3. Allow at least 5 GB of free disk space per build, plus room for your game. Download and extract this repository's source ZIP, then open Terminal in the extracted directory.

1. Run `bash build.sh --check` to test the toolchain and layouts without loading a game.
2. Run **one** of the commands below. For an extracted game, select the folder containing `code/cking.rpx`, `content` and `meta`. For a disc image, follow the [upstream requirements](https://github.com/cheemu21/kid-with-sister-hd-ios-port/tree/d2f72324a8f5ec445aaebfb45d563a3edc6f9d75#requirements) for your own dump and Python dependencies.
3. The script prints the path to `Personal.ipa`. Sign it with your own setup and install it on your own device. Back up saves before updating and use the same signing identity and bundle ID for later builds.

```sh
bash build.sh --game "/path/to/extracted-game"
# Or, for a disc image
bash build.sh --image "/path/to/game.wux"
```

Each run creates a new folder under `local/`. No game data is needed for the shell test. The script downloads public source, applies [the Duo changes](duo.patch) and runs the upstream build on your Mac. Build outputs, game files, keys, saves and generated source must stay off GitHub.

## In the game

| Where | What to try |
| --- | --- |
| Title screen | Choose GamePad for dual screen or Pro Controller for full screen |
| GamePad screen | Put the TV above or below the GamePad in portrait |
| Landscape | Use the size shortcut or DualSense touchpad click to toggle 25% and 60% |
| Graphics | Start at 125% internal resolution, 16× filtering and FXAA off |
| Frame rate | Choose interpolated 60 FPS or original 30 FPS |

Skippable story scenes use 16:9 framing. If you see artifacts, compare the same scene at 30 FPS. For additional thermal headroom, try 100% resolution. No sustained frame rate is guaranteed.

## Testing and attribution

The no-game iOS shell compiled and 154,560 layout cases passed. The pause menu and one room entry were checked on an iPhone Duo development build. Other rooms may still show artifacts. In beta 2, full and lightweight Mac IPAs passed archive and signature checks with an extracted USA copy. The lightweight app path was exercised through the packaged builder’s command mode. Disc-image input, fresh installation and gameplay with these outputs remain untested. [Report an issue](REPORTING.md).

Based on [cheemu21’s iOS port](https://github.com/cheemu21/kid-with-sister-hd-ios-port/tree/d2f72324a8f5ec445aaebfb45d563a3edc6f9d75). [Credits](CREDITS.md) · [MPL 2.0](LICENSE). The source patches retain the upstream license. This independent project has no affiliation with Nintendo or the upstream teams.

Game imagery and names belong to their respective owners. The code license does not grant rights to the artwork.

## More Zelda projects for iPhone Duo

[Majora's Mask](https://github.com/mgc-del/2Ship-Duo) · [Twilight Princess](https://github.com/mgc-del/Dusklight-Duo)
