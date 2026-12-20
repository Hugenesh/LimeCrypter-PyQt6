# LimeCrypter-PyQt6

A PyQt6 desktop reimplementation inspired by the compact, group-box workflow of [NYAN-x-CAT/Lime-Crypter](https://github.com/NYAN-x-CAT/Lime-Crypter). This is an independent Python implementation, not a line-for-line port.

## Download for Windows

Open the repository's [Releases](https://github.com/Hugenesh/LimeCrypter-PyQt6/releases) page and download **LimeCrypter-Setup.exe**. Run the installer and follow the setup wizard. The optional desktop shortcut can be selected during installation.

The release also includes **LimeCrypter.exe** as a portable build.

## Build a release

The GitHub Actions workflow at `.github/workflows/release.yml` builds on Windows, packages the application with PyInstaller, creates a Windows installer with Inno Setup, and publishes both EXE files to a GitHub Release.

- To build and publish a test/prerelease, open **Actions → Build Windows EXE and Installer → Run workflow**.
- To publish a versioned release, push a tag such as `v1.0.1`.

## Included

- Lime-style single-window workflow: Select a file, Protection options, Output, Assembly, Build.
- PyInstaller packaging for Python application entry points.
- AES-256-GCM encryption for separate data/assets (the key is saved separately; protect it).
- SHA-256 integrity manifest generation.
- Lightweight static PE/file inspection.
- Assembly metadata and `.ico` selection dialogs.

## Important limitations

The original project includes process-injection and persistence-oriented functionality. This edition does not implement process injection, stealth installation, registry persistence, payload hiding, or antivirus-evasion behaviour. It does not claim to make reverse engineering impossible.

The Python protection selector is currently a UI placeholder and does not transform source code. The metadata dialog collects values but version-resource embedding is not yet implemented. For EXE inputs, the app performs inspection and integrity-manifest generation; it does not repack or encrypt executable code.

## Run from source

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

For Windows EXE builds, build on Windows. PyInstaller generally targets the operating system on which it runs.

## Additional project: Neon Coast: After Hours

This repository also contains an original, fan-made open-world driving game prototype in `games/Neon-Coast-After-Hours/`. It has a separate Electron app and build workflow, so it does not replace or change LimeCrypter.

- [Open the game source folder](games/Neon-Coast-After-Hours/)
- [Download the Windows/macOS build artifacts](https://github.com/Hugenesh/LimeCrypter-PyQt6/actions/workflows/neon-coast-build.yml)
- [Read the game instructions](games/Neon-Coast-After-Hours/README.md)

The game is genre-inspired only; it is not GTA VI, is not affiliated with Rockstar Games, and uses original names and artwork. Push a tag like `neon-coast-v0.1.0` to build a GitHub Release with the Windows `.exe` installer and macOS `.dmg`. macOS community builds are unsigned and not notarized.
