PULSE MASSAGE — standalone Windows EXE build

This project builds a single-file Windows executable that includes Python and
the app dependencies. The target Windows computer does not need Python or
separate libraries installed.

IMPORTANT:
- The EXE itself still has to be downloaded once.
- This workspace cannot directly compile a Windows binary.
- GitHub Actions can build it on a Windows runner.

Build:
1. Create a GitHub repository and upload the contents of this folder.
2. Open the repository's Actions tab.
3. Run "Build Pulse massage EXE" (or push to main).
4. Open the completed workflow run and download artifact
   "Pulse-massage-Windows".
5. Extract the artifact and run "Pulse massage.exe".

Demo exit code: 7391
ESC always exits the demo.

This is a fictional horror demo only. It does not disable Windows,
block system recovery, prevent access to the desktop, or persist at startup.
