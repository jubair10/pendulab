# Pendulab


A simple pendulum simulation based on numerical integration in Python and Pyglet. It integrates equations of motion with velocity verlet and shows the angle, angular velocity, emergies live

![Demo](docs/demo.gif)


## Controls 
|Key|Action|
|---|------|
| R |Reset the pendulum to its starting angle|
| Space | Pause and Resume |

The HUD panel shoes $\theta, \omega, \alpha$ and the kinetic , potential and total energy.

## Parameters
 When executing, type this `--help` at the end as argument.
 You will see something like this
 ```
 usage: pendulab.exe [-h] [-theta THETA] [-m M] [-g G] [-l L]

Pendulab - 2d pendulum simulation

options:
  -h, --help    show this help message and exit
  -theta THETA  Initial theta of the pendulum
  -m M          Mass of the bob min(m, 10L)
  -g G          Gravitational Acceleration
  -l L          Length from pivot to the ball's midpoint
 ```



## Physics

State is (θ, ω), with θ measured from the downward vertical.

- Equation of motion: α = −(g/L)·sin θ
- Energy, with the bottom as zero: E = ½·m·L²·ω² + m·g·L·(1 − cos θ)
- Integrator: velocity Verlet, which keeps energy in a bounded band for this system.


## Access
To run without installing you must have `uv` installed
```
uvx --from https://github.com/jubair10/pendulab.git pendulab
```
or 


```
git clone https://github.com/jubair10/pendulab.git
cd pendulab
uv sync
uv run pendulab
```
or 
PyInstaller Build
```
uv run --with pyinstaller pyinstaller --onefile --name pendulab --add-data "src/pendulab/assets;pendulab/assets" run.py
```

[Formulas and Glossary](docs/Formulaes%20and%20Glossary.md)
