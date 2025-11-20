# AIO_LAB - Adaptive Intelligence & Optimization Laboratory (skeleton)

This repository is the starter skeleton for the course project.
It includes:
- Monte Carlo simulator (sequential + multiprocessing)
- Basic optimizers (Rosenbrock + Golden Section)
- Adaptive Intelligence Engine (simple decision logic)
- REST client module (uses `requests`)
- A minimal Tkinter GUI to run simulations

Files of interest (brief):
- run_app.py : launches the GUI
- pp2/simulation/monte_carlo.py : Monte Carlo implementations
- pp2/optimization/optim.py : Rosenbrock and Golden section
- pp2/intelligence/aie.py : Adaptive Intelligence Engine (simple)
- pp2/server/client.py : REST helpers (GET/POST)
- pp2/gui/app_gui.py : minimal Tkinter GUI

How to run (locally):
1. Create a virtualenv and install requirements from requirements.txt
2. Run `python run_app.py`
