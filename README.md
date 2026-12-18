# LimeCrypter-PyQt6

A PyQt6 desktop reimplementation inspired by the compact, group-box workflow of [NYAN-x-CAT/Lime-Crypter](https://github.com/NYAN-x-CAT/Lime-Crypter). This is an independent Python implementation, not a line-for-line port.

## Included

- Lime-style single-window workflow: Select a file, Protection options, Output, Assembly, Build.
- Python application packaging through PyInstaller.
- AES-256-GCM encryption for separate data/assets (the key is saved separately; protect it).
- SHA-256 integrity manifest generation.
- Lightweight static PE/file inspection.
- Assembly metadata and `.ico` selection dialogs.

## Intentionally not included

The original project includes process-injection and persistence-oriented functionality. This edition does not implement process injection, stealth installation, registry persistence, payload hiding, or antivirus-evasion behaviour. It does not claim to make reverse engineering impossible. The current metadata dialog is UI/configuration only; embedding version resources is not yet implemented. The Python protection selector is a UI placeholder and does not currently transform source code.

## Setup

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

For EXE output, run on Windows and install PyInstaller in the same environment. PyInstaller generally builds for the OS on which it runs.

## License and attribution

This project is inspired by the interface/workflow of Lime-Crypter by NYAN CAT. The original repository is MIT-licensed. This reimplementation is separately authored; see `LICENSE` for this project's license and attribution.
