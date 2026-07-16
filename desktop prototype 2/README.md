# Desktop Kitten 🐱

A tiny pixel-art cat that lives on your screen. It wanders around, gets
curious when your mouse comes near, can be picked up and dragged, and
can do a few small real file chores from its right-click menu.

## What it does

- **Wanders** back and forth near the bottom of your screen, sits, naps.
- **Reacts to your mouse** — if the cursor gets close it perks up and
  paws toward it, then goes back to wandering.
- **Left-click and drag** picks it up and moves it anywhere.
- **Plain left-click** (no drag) pets it — it purrs and shows a little
  speech bubble.
- **Right-click** (or Control-click) opens its menu:
  - *Tidy up Desktop by file type* — sorts loose Desktop files into
    folders like Images/Documents/Spreadsheets/Other. Only **moves**
    files, never deletes anything, and asks you to confirm first.
  - *Find old Downloads (30+ days)* — just reports what's old, doesn't
    touch anything.
  - *Count files in a folder...* — pick any folder, get a file count
    and total size.
  - *Watch Desktop for new files* — toggle on and the cat will meow a
    speech bubble whenever a new file lands on your Desktop.
  - *Nap*, *Quit*.

## Setup (macOS)

You already have Python 3.12 and Pillow working, so no Homebrew needed.

1. Save this whole `pet` folder somewhere, e.g. `~/DesktopKitten/`.
2. Open Terminal and run:

   ```
   cd ~/DesktopKitten
   python3 desktop_pet.py
   ```

3. The cat should appear near the bottom of your screen. To stop it,
   use **Quit** in its right-click menu, or press Ctrl+C in Terminal.

### If it doesn't appear / errors out

- `ModuleNotFoundError: No module named 'tkinter'` — your Python build
  doesn't include Tk. Reinstall Python from python.org (the official
  installer bundles Tk); the `python3` from python.org, not a stray
  Homebrew one, is what you want.
- The cat window shows a **solid magenta background** instead of being
  transparent — that means your Tcl/Tk version doesn't support the
  `-transparent` window attribute. It'll still work, just with a
  colored box behind the cat. Let me know if you hit this and I'll
  give you a workaround.
- The cat overlaps your **Dock** — open `desktop_pet.py`, find
  `BOTTOM_MARGIN = 90` near the top, and raise that number.

### Known limitation

It'll show up as a running app in your Dock (a plain `python3`
process) — there's no clean way to hide that without an extra
dependency. Not harmful, just a little icon while it runs.

## Making it start automatically (optional)

If you want the cat to launch whenever you log in: System Settings →
General → Login Items → add a small shell script that runs
`python3 /full/path/to/desktop_pet.py`. Ask me if you'd like that
script written out.
