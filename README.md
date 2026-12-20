# Neon Coast: After Hours

**An original open-world coastal driving sandbox set in San Aurelia.**

Explore a neon-lit coastal city, find a ride, take on contracts, outrun patrols and build your cash. This is an independent 2D game prototype inspired by the open-world crime-sandbox genre. It is **not Grand Theft Auto VI**, does not use Rockstar assets, and is not affiliated with Rockstar Games.

<p align="center">
  <strong>Source code · Windows installer · macOS disk image</strong><br>
  <a href="https://github.com/Hugenesh/Neon-Coast-After-Hours./tree/main/games/Neon-Coast-After-Hours">Game source</a> ·
  <a href="https://github.com/Hugenesh/Neon-Coast-After-Hours./actions/workflows/neon-coast-build.yml">Build workflow</a> ·
  <a href="https://github.com/Hugenesh/Neon-Coast-After-Hours./actions">Build artifacts</a>
</p>

## Game features

- Explore a scrollable fictional coastal city with distinct districts, roads, parks and waterfront.
- Walk around, sprint and enter or exit nearby vehicles.
- Drive with arcade-style steering, acceleration and handbrake controls.
- Encounter ambient traffic and pedestrians.
- Raise your wanted heat and evade pursuing police.
- Take on three contracts with cash rewards and destination objectives.
- Use the minimap, speed display, clock and cash HUD.
- Automatically save your local cash and position in the game browser storage.

## Screenshots and preview

The current release is an early **2D top-down prototype**. It is not a full 3D open-world game. The city, vehicle handling, mission logic and police system are foundations for future expansion.

## Download for Windows and macOS

Open [GitHub Actions](https://github.com/Hugenesh/Neon-Coast-After-Hours./actions/workflows/neon-coast-build.yml) and select the latest successful **Neon Coast - Windows and macOS Builds** run.

Download the artifact for your platform:
- **Windows:** `.exe` installer
- **macOS:** `.dmg` disk image

Build artifacts are uploaded by GitHub Actions and are not committed to the source tree. A tagged build such as `neon-coast-v0.1.0` also publishes a GitHub Release containing both installers after both platform jobs succeed.

**macOS note:** Community builds are unsigned and not notarized. macOS may display a security warning when opening the app.

## Run from source

Requirements: Node.js 22 or newer and npm.

```bash
cd games/Neon-Coast-After-Hours
npm install
npm start
```

## Controls

| Key | Action |
|---|---|
| WASD / Arrow keys | Move or steer |
| E | Enter or exit a nearby vehicle |
| Shift | Sprint on foot |
| Space | Handbrake |
| F | Increase wanted heat |
| Esc | Pause |

## Build installers locally

Run these commands from `games/Neon-Coast-After-Hours`:

```bash
npm install
npm run dist:win   # Build the Windows installer on Windows
npm run dist:mac   # Build the macOS DMG on macOS
```

The dedicated workflow is [`.github/workflows/neon-coast-build.yml`](https://github.com/Hugenesh/Neon-Coast-After-Hours./blob/main/.github/workflows/neon-coast-build.yml). It builds the two platforms on separate GitHub-hosted runners and uploads the installers as artifacts.

## Project links

- **Repository:** https://github.com/Hugenesh/Neon-Coast-After-Hours.
- **Game source:** https://github.com/Hugenesh/Neon-Coast-After-Hours./tree/main/games/Neon-Coast-After-Hours
- **Builds and downloads:** https://github.com/Hugenesh/Neon-Coast-After-Hours./actions/workflows/neon-coast-build.yml
- **Releases:** https://github.com/Hugenesh/Neon-Coast-After-Hours./releases

## Other project in this repository

The original **LimeCrypter-PyQt6** desktop utility remains in the repository root. Its source and existing Windows release workflow have been retained; the game is isolated in `games/Neon-Coast-After-Hours/` with its own packaging workflow.

## License

The game source is released under the MIT License. See [LICENSE](LICENSE). All names and game content in this prototype are original. Grand Theft Auto and GTA VI are trademarks of their respective owner; this project is an unofficial genre-inspired fan project and is not endorsed by Rockstar Games.
