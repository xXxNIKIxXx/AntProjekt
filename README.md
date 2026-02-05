# Ameisenalarm (Ant Alarm)

This repository contains small ant-foraging simulations implemented in
pure Python. There are two main variants:

- `Better_Default.py` — a matplotlib-based animation showing ant
	movement and food collection. The script detects whether matplotlib
	is using an interactive backend and will save the animation to
	`animation.gif` when running under a non-interactive backend (e.g.
	`Agg`).
- `Default.py` — a simpler matplotlib example that returns a
	`FuncAnimation` object for saving or interactive display.
- `AntInPyGame.py` — a realtime, interactive pygame version with
	sprites and a player-controlled character.

Contents
 - `Better_Default.py` — commented, non-interactive-safe matplotlib
	 animation of ants, nests, food sources and queen logic.
 - `Default.py` — a compact animation example that returns the
	 `FuncAnimation` for external handling.
 - `AntInPyGame.py` — a playable pygame build (requires sprite files in
	 `designs/`).
 - `designs/` — expected image assets used by the pygame version.

Requirements
 - Python 3.8+ (virtualenv recommended)
 - matplotlib
 - Pillow (for saving GIFs via matplotlib's PillowWriter)
 - pygame (if you want to run the interactive `AntInPyGame.py`)

Install (recommended)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Running

- Run the matplotlib animation (non-interactive backends will save a
	GIF):

```powershell
python Better_Default.py
```

If your environment uses an interactive matplotlib backend (for
example when running locally with a GUI), the script will call
`pylab.show()` to display the animation window. If the backend is
non-interactive (common in headless CI or servers), the animation will
be written to `animation.gif` in the project root.

- Run the simpler example which returns the animation object:

```powershell
python Default.py
```

- Run the pygame interactive simulation (requires the `designs/`
	images):

```powershell
python AntInPyGame.py
```

Notes and Tips
 - `Better_Default.py` and `Default.py` share similar world model
	 classes (`World`, `Nest`, `Ant`, `Queen`, `Food`). The matplotlib
	 scripts create animations and are intended for visualization and
	 demonstration.
 - `AntInPyGame.py` is a different front-end using `pygame` and sprite
	 artwork. Ensure the `designs/` folder contains the expected PNG
	 files (ant, ant_nest, ant_guard, food_full, food_empty,
	 background, rival) for the game to run without errors.
 - If you see warnings about non-interactive backends (e.g.
	 "FigureCanvasAgg is non-interactive"), the script will save the
	 animation instead of calling `show()`.

Contributing
 - Improvements welcome: better pathfinding for ants, pheromone
	 trails, performance optimizations, or converting the matplotlib
	 animation into an interactive GUI.

License
 - No license file is included. If you plan to publish or share this
	 project, consider adding an explicit license (MIT, Apache-2.0,
	 etc.).

Contact
 - This is a small demo project — open an issue or pull request with
	 suggestions or fixes.
