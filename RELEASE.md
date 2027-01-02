# Wind Waker HD for iPhone Duo · Beta 5

- **Controller rumble.** In Pro Controller mode, game vibration now plays through compatible controllers when iOS exposes their haptics. Support varies by controller and connection mode.
- **Cutscene flicker.** The renderer keeps drawing data available until the GPU finishes using it. During dialogue and scene changes, it can briefly hold the previous frame to avoid showing missing textures. You may still see a short pause the first time an effect appears.
- **Lower memory use.** The renderer reuses equivalent Metal shaders and pipelines and limits background compilation. This reduces memory pressure during sequences such as opening the pirate ship chest.

The 60 FPS target, graphics settings and blue sailboat icon are unchanged. Rebuild and sign your IPA to get the fixes.

**Testing on iPhone Duo.** Rumble worked on a connected controller, and the pirate ship chest opened successfully after the memory update. A replay of the Tetra conversation and Forsaken Fortress camera pan showed no repeat of the earlier flash. That replay used cached shaders. First-time scenes and the pirate room switch still need more testing.

## Downloads

Use your own supported USA Wii U game. The builders download pinned public source and process your game locally. Sign the resulting IPA yourself and keep it private.

- **DuoBuilder-macOS.zip** — recommended. Universal SwiftUI app for macOS 13+. Requires full Xcode with the iOS SDK, CMake, Git and Python 3. Ad hoc signed, without Apple notarization. Extract and select the game and destination. Choose **Build IPA**.
- **DuoBuilder-Windows-preview.zip** — experimental. Extract and run **Launch.cmd** after [setting up the required tools](https://github.com/mgc-del/WindWakerHD-Duo/blob/v0.1.0-beta.5/builder/WINDOWS.md). Requires an extracted US game, Python, Git, Zig and a Mach-O linker. The backend was exercised on macOS. Native Windows and on-device operation are unverified.
- **SHA256SUMS.txt** — hashes for the two builder downloads.

The iPhone tests used personal builds. The public packages passed layout, transition, frame hold and iOS link checks on Mac. Fresh installations, native Windows builds and WUD/WUX input remain unverified. Back up saves and keep a working installation. See [setup and limitations](https://github.com/mgc-del/WindWakerHD-Duo/tree/v0.1.0-beta.5#build-your-ipa).
