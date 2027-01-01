# Wind Waker HD for iPhone Duo · Beta 3

- Opening **Items** in Pro Controller mode now keeps the picture steady. A hidden GamePad could briefly add black bars. Dual-screen layouts also switch framing faster.
- Entering a room for the first time should show fewer gaps in the scenery. If the room is still rendering, the TV can briefly hold the last complete frame while the game and GamePad continue running.

The 60 FPS target and graphics settings are unchanged. Rebuild your personal IPA to get these fixes.

## Downloads

Use your own supported USA Wii U game. The builders download pinned public source and process your game locally. Sign the resulting IPA yourself and keep it private.

- **DuoBuilder-macOS.zip** — recommended. Universal SwiftUI app for macOS 13+. Requires full Xcode with the iOS SDK, CMake, Git and Python 3. Ad hoc signed, without Apple notarization. Extract and select the game and destination. Choose **Build IPA**.
- **DuoBuilder-Windows-preview.zip** — experimental. Extract and run **Launch.cmd** after [setting up the required tools](https://github.com/mgc-del/WindWakerHD-Duo/blob/v0.1.0-beta.3/builder/WINDOWS.md). Requires an extracted US game, Python, Git, Zig and a Mach-O linker. The backend was exercised on macOS. Native Windows and on-device operation are unverified.
- **SHA256SUMS.txt** — hashes for the two builder downloads.

Both fixes were checked on an iPhone Duo development build in limited gameplay. Beta 3 passed layout and room transition tests on Mac. Full and lightweight Mac packages were tested with an extracted game in beta 2. Fresh installs, gameplay with the new outputs and WUD/WUX input were not tested. Back up saves and keep a working installation. See [setup and limitations](https://github.com/mgc-del/WindWakerHD-Duo/tree/v0.1.0-beta.3#build-your-ipa).
