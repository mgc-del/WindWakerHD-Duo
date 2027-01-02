# Wind Waker HD for iPhone Duo · Beta 4

Both builders now use the blue sailboat icon. Rebuild your personal IPA to update the Home Screen icon. The game code and graphics settings are unchanged from beta 3.

## Downloads

Use your own supported USA Wii U game. The builders download pinned public source and process your game locally. Sign the resulting IPA yourself and keep it private.

- **DuoBuilder-macOS.zip** — recommended. Universal SwiftUI app for macOS 13+. Requires full Xcode with the iOS SDK, CMake, Git and Python 3. Ad hoc signed, without Apple notarization. Extract and select the game and destination. Choose **Build IPA**.
- **DuoBuilder-Windows-preview.zip** — experimental. Extract and run **Launch.cmd** after [setting up the required tools](https://github.com/mgc-del/WindWakerHD-Duo/blob/v0.1.0-beta.4/builder/WINDOWS.md). Requires an extracted US game, Python, Git, Zig and a Mach-O linker. The backend was exercised on macOS. Native Windows and on-device operation are unverified.
- **SHA256SUMS.txt** — hashes for the two builder downloads.

Beta 3 passed layout and room transition tests on Mac. Full and lightweight Mac packages were tested with an extracted game in beta 2. Fresh installs, gameplay with the new outputs and WUD/WUX input were not tested. Back up saves and keep a working installation. See [setup and limitations](https://github.com/mgc-del/WindWakerHD-Duo/tree/v0.1.0-beta.4#build-your-ipa).
