<img src="Icon.png" width="88" alt="">

# Wind Waker HD · Duo

**Unofficial · iOS 16+ · ARM64 · Source release**

Use both halves of the Duo for the TV and GamePad, or choose Wii U Pro Controller for a single full-screen view. The 60 FPS option interpolates between 30 game updates per second.

**Build on your own Mac.** This repository contains source changes and a build helper. You supply your own USA Wii U copy. The resulting executable contains recompiled game code even if the content folder is removed. Keep your entire local build private.

<p align="center">
  <a href="Gameplay.png"><img src="Gameplay.png" width="49%" alt="Landscape gameplay on the Duo"></a>
  <a href="Portrait.png"><img src="Portrait.png" width="24%" alt="Portrait dual-screen layout on the Duo"></a>
  <a href="Swapped.png"><img src="Swapped.png" width="24%" alt="Portrait with screen order reversed"></a><br>
  <a href="Inset25.png"><img src="Inset25.png" width="49%" alt="GamePad inset at 25%"></a>
  <a href="Inset60.png"><img src="Inset60.png" width="49%" alt="GamePad inset at 60%"></a>
</p>

*Duo development build. The top row shows full-screen gameplay and both portrait layouts. The bottom row compares the 25% and 60% GamePad insets.*

## Quick start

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

The no-game iOS shell compiled and 154,560 layout cases passed. The development build has limited gameplay coverage. The complete personal build path from this release still needs a clean test with a user-owned dump. [Report an issue](REPORTING.md).

Based on [cheemu21’s iOS port](https://github.com/cheemu21/kid-with-sister-hd-ios-port/tree/d2f72324a8f5ec445aaebfb45d563a3edc6f9d75). [Credits](CREDITS.md) · [MPL 2.0](LICENSE). The source patches retain the upstream license. This independent project has no affiliation with Nintendo or the upstream teams.

Game imagery and names belong to their respective owners. The code license does not grant rights to the artwork.
