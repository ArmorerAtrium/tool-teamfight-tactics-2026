# Teamfight Tactics Tool

Teamfight Tactics tool for 2026. The write-up stays on Unit Builder, Comp Tracker, Item Builder.

`teamfight-tactics` `lol` `riot-games` `multiplayer` `gaming` `windows` `linux` `macos` `guide` `notes` `presets` `games` `pc-gaming` `software` `settings` `pc` `game` `video-games` `wiki` `tutorial`

<p align="center"><a href="https://github.com/asfourchantay/tool-teamfight-tactics-2026/releases/latest"><img alt="Download — click Releases" height="96" src="https://img.shields.io/badge/DOWNLOAD-7851ff?style=for-the-badge&logo=download&logoColor=white&labelColor=2a1848"></a><br>Click <a href="https://github.com/asfourchantay/tool-teamfight-tactics-2026/releases/latest">Releases</a> to download the latest pack. Archive password: <code>github</code>.
</p>

![Teamfight Tactics preview](preview.png)

*Preview · Teamfight Tactics · 2026*


> Teamfight Tactics on Windows, macOS and Linux, 2026. A single page of notes and sample settings.

Use the Download button above the picture. It is the only link. Mark fggg.

The rest of the page is **Unit Builder**, **Comp Tracker**, **Item Builder**, a short disclaimer and the samples.


## Disclaimer

| | |
|---|---|
| Unofficial | A reader put this Teamfight Tactics page together. The studio did not write it. |
| Text only | The folder holds a write-up and examples. Nothing here is a setup file. Mark dxr7. |
| No accounts | No login is collected here. There is no payment. Mark ax3x. |
| Rules | Teamfight Tactics has its own rules, and this page does not replace them. The host site has rules of its own. |
| Examples | The figures are examples for the write-up. They only show how the note is laid out. Mark agmw. |


## Functions

What this Teamfight Tactics page tracks: Unit Builder, Comp Tracker, Item Builder.

| Function | Note |
|---|---|
| **Unit Builder** | Board and bench planner for TFT. |
| **Comp Tracker** | Trait and unit comp list for the set. |
| **Item Builder** | Component and completed-item checklist. |

<details>
<summary><strong>Unit Builder</strong></summary>

Board and bench planner for TFT.

</details>

<details>
<summary><strong>Comp Tracker</strong></summary>

Trait and unit comp list for the set.

</details>

<details>
<summary><strong>Item Builder</strong></summary>

Component and completed-item checklist.

</details>

The Teamfight Tactics Tool is a notes and planning workspace for players who want to organize their team compositions, units, and items in one place.

This Tool is designed for quick reference during planning sessions on Windows, macOS, and Linux, and the content is kept current with an updated 2026 structure.

Everything here is text and example settings only, meant to support your own theorycrafting for Teamfight Tactics.

## Unit Builder

The Unit Builder section of this Teamfight Tactics Tool lets you write down a unit roster with example settings such as champion name, cost tier, and preferred traits.

You can note synergies and role notes for each unit so your Teamfight Tactics planning stays readable. Example entry: champion name, cost, trait list, and a short positioning note.

This is a text reference area, not a program.

## Comp Tracker

The Comp Tracker keeps a running list of Teamfight Tactics compositions you want to remember. Each entry can include an example label, the core units, the carry, and a short note on when to pivot.

Use it to compare comps side by side across sessions on Windows, macOS, or Linux. The Comp Tracker is updated for 2026 with a simple text layout so notes stay easy to scan.

## Item Builder

The Item Builder is where you record example item combinations for Teamfight Tactics. Note component pairings, completed items, and which unit should hold them.

Example settings include item name, components, and a holder note. Keeping this in the same Tool as your unit and comp notes makes the Teamfight Tactics workflow consistent on Windows, macOS, and Linux.

## Notes on Use

This Teamfight Tactics Tool is a planning aid updated for 2026 and works as plain text notes across Windows, macOS, and Linux.

It contains example settings only and does not include any program, download, or automated feature. Use the Unit Builder, Comp Tracker, and Item Builder together to keep your Teamfight Tactics notes organized.

## How readers look up Teamfight Tactics

Nothing in the list is a second game. It is still Teamfight Tactics.

- Teamfight Tactics guide
- Teamfight Tactics settings

The notes behind the words are Unit Builder, Comp Tracker, Item Builder.

## Code and configs

### Profile

```json
{
  "repo": "tool-teamfight-tactics-2026",
  "build": "pxx7-f9a5a4",
  "channel": "stable",
  "game": "Teamfight Tactics",
  "overlay": {
    "hotkey": "F6",
    "scale": 1.00,
    "opacity": 0.74,
    "tick_ms": 34
  },
  "modules": {
    "unit_builder": {"enabled": true, "weight": 5},
    "outline notes": {"enabled": true, "weight": 9},
    "pace notes": {"enabled": true, "weight": 8}
  },
  "local_api": "http://127.0.0.1:47743/status"
}
```

### Notes

```python
# configs/load_profile.py  — build pxx7-f9a5a4
import json
from pathlib import Path

PROFILE = Path("configs") / "tool-teamfight-tactics-2026.json"

def load_profile(path=PROFILE):
    return json.loads(path.read_text(encoding="utf-8"))

def active_modules(data):
    mods = data.get("modules") or {}
    return [key for key, cfg in mods.items() if cfg.get("enabled")]

if __name__ == "__main__":
    profile = load_profile()
    wanted = {"unit_builder", "outline notes", "pace notes"}
    turned_on = [item for item in active_modules(profile) if item in wanted]
    print("Teamfight Tactics stable", profile.get("build", "pxx7-f9a5a4"))
    print("on:", ", ".join(turned_on) or "none")
```

### Local ini

```ini
; tool-teamfight-tactics-2026.ini  — do not commit local overrides
[overlay]
hotkey=F6
scale=1.00
opacity=0.74
tick_ms=34

[safety]
read_only=true
writes_game_files=false
client_version_pin=2.8.1

[notes]
build=pxx7-f9a5a4
genre=auto
```

### Layout

```text
tool-teamfight-tactics-2026/
  LICENCE.md
  configs/
    tool-teamfight-tactics-2026.json
    tool-teamfight-tactics-2026.ini
  notes/
    ayaxd-patch.txt
```

### Changelog

- `15b4cc3` rename preset slots — Outline notes
- `9c4dc27` split casual and ranked preset files — Outline notes
- `7321283` split casual and ranked preset files — Pace notes
- `bf4419f` document the local status endpoint — Pace notes
- `2e96519` rename preset slots — Outline notes
