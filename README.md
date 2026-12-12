# Pendulab


A simple pendulum simulation based on numerical integration in Python and Pyglet. It integrates equations of motion with velocity verlet and shows the angle, angular velocity, emergies live

![Demo](assets/demo.gif)

```
git clone https://github.com/jubair10/pendulab.git
cd pendulab
uv sync
uv run pendulab
```


## Controls 
|Key|Action|
|---|------|
| R |Reset the pendulum to its starting angle|
| Space | Pause and Resume |

The HUD panel shoes $\theta, \omega, \alpha$ and the kinetic , potential and total energy.

## Parameters
Edit the `settings` dictionary at the top of the `main.py`.


## Physics

State is (θ, ω), with θ measured from the downward vertical.

- Equation of motion: α = −(g/L)·sin θ
- Energy, with the bottom as zero: E = ½·m·L²·ω² + m·g·L·(1 − cos θ)
- Integrator: velocity Verlet, which keeps energy in a bounded band for this system.
