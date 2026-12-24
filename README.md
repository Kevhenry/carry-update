# carry-update

Signed update feeds for Carry products: [CarryCards](https://carrycards.com),
CarryDice and CarryBoards.

Boards read this repository directly, so it is public. It holds only what a
board downloads: no source code, and never a signing key.

| Game | Released updates | Test updates |
|---|---|---|
| CarryCards | `carrycards/ota.json` | `carrycards/ota-dev.json` |
| CarryDice | `carrydice/ota.json` | `carrydice/ota-dev.json` |
| CarryBoards | `carryboards/ota.json` | `carryboards/ota-dev.json` |

The firmware files are attached to this repository's Releases. Their tags start
with the game's name: `carrydice-v0.3.0`, or `carrydice-dev-v0.3.0` for a test build.

## A manifest

```json
{
  "product": "carrydice",
  "hasUpdate": true,
  "version": "0.3.0",
  "build": 155,
  "url": "https://github.com/Kevhenry/carry-update/releases/download/carrydice-v0.3.0/carrydice-0.3.0-b155.bin",
  "signature": "<128 hex digits>"
}
```

`{"product": "carrydice", "hasUpdate": false}` means there is nothing to install yet.

A board installs an image only when its Ed25519 signature is good, the image is
stamped for the game the board runs, and it is not older than what the board
already runs. Nothing in a manifest can override that.

Each game's release workflow writes these files. Don't edit them by hand.
`python3 tools/check.py` checks them, and runs on every push.
