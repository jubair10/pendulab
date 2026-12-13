import pyglet
from .physics import update_physics, reset_physics
import numpy as np
import argparse
from collections import deque
import pathlib

def main() -> None:

    parser = argparse.ArgumentParser(description="Pendulab - 2d pendulum simulation")

    parser.add_argument("-theta", help="Initial theta of the pendulum", type=float, default=90)
    parser.add_argument("-m", help="Mass of the bob min(m, 10L)", type=int, default=20)
    parser.add_argument("-g", help="Gravitational Acceleration", type=float, default=9.81)
    parser.add_argument("-l", help="Length from pivot to the ball's midpoint", type=float, default=4)

    args = parser.parse_args()

    # settings
    settings = {
        "m": args.m if args.m < 10*args.l else 10*args.l,
        "L": args.l,
        "g": args.g,
        "theta0_deg": np.radians(args.theta), # it must be in radian
        "pivot": (370, 535),
        "scale": 30,
    }


    fps=120
    PHYSC_DT = 1/fps
    WIDTH, HEIGHT = 740, 740
    stopped = False

    batch = pyglet.graphics.Batch()

    # for anti aliasing. maybe it's doing anti-aliasing
    config = pyglet.gl.Config(double_buffer=True, sample_buffers=1, samples=4, depth_size=8)
    window = pyglet.window.Window(
        WIDTH, HEIGHT, "Pendulab", config=config
    )
    # without a background the simulation wouldn't look good 🙂

    bg_image = pyglet.image.load(pathlib.Path(__file__).parent / "assets" / "background.png")
    bg_sprite = pyglet.sprite.Sprite(img=bg_image, x=0, y=0, batch=batch)


    bob = pyglet.shapes.Circle(
        *settings["pivot"], radius=settings["m"] * 30/settings["scale"],
        color=(214, 177, 89, 255),
        batch=batch
    )

    rod = pyglet.shapes.Line(
        *settings["pivot"], *settings["pivot"],
        thickness=5, color=(255, 100, 100, 255), 
        batch=batch
    )



    document = pyglet.text.decode_text("Highlighted Text")
    document.set_style(0, len(document.text), dict(
        font_size=14,
        color=(255, 255, 255, 255),
        background_color=(20, 20, 20, 180)  
    ))
    layout = pyglet.text.layout.TextLayout(document,x=window.width // 25, y=window.height - 25, width=window.width * (1-1//15), anchor_y="top", multiline=True, batch=batch)

    # Initialize and Update physics
    reset_physics(settings=settings)


    sim_time = 0
    crossings = []
    prev_theta = settings["theta"]
    energies = deque(maxlen=100)
    del_time = 0 # for text buffering to reduce rendering everyframe

    def update(dt):
        nonlocal sim_time, prev_theta
        dt = min(dt, 0.05)
        sim_time += dt
        update_physics(dt, settings)

        # Calculating Period Time Of the simulation
        if prev_theta > 0 >= settings["theta"]:
            crossings.append(sim_time)
            if len(crossings) > 1:
                print(f"period: {crossings[-1] - crossings[-2]:.3f}s")
                settings["period"] = crossings[-1] - crossings[-2]
        prev_theta = settings["theta"]


        energies.append(settings["E_total"]) # seems like it was unnecessary. i'll keep it though
        layout.document.text = f"Pendulab - Physics Simulation\nTime: {sim_time:.2f}s\nTheta: {(settings['theta']*180/np.pi):.2f} deg\nOmega: {settings['omega']:.2f} rad/s\nAlpha: {settings['alpha']:.2f} rad/s²\nE_p: {settings['E_p']:.2f} J\nE_k: {settings['E_k']:.2f} J\nE_total: {settings['E_total']:.2f} J ± {np.std(energies):.3f}{f"\nPeriod: {settings['period']:.3f}s" if settings['period'] else ""}\nR to reset ~ Space to Pause/Resume"

        bx, by = settings["pivot"][0] + settings["position"][0] * settings["scale"], settings["pivot"][1] + settings["position"][1] * settings["scale"]
        rod.x2, rod.y2 = bob.x, bob.y = bx, by




    @window.event
    def on_draw():
        window.clear()
        batch.draw()

    @window.event
    def on_key_press(symbol, modifiers):
        nonlocal stopped, sim_time, prev_theta
        if symbol == pyglet.window.key.R:
            # i ensured resetting all the varibale needed for resetting i guess
            reset_physics(settings=settings)
            sim_time = 0
            prev_theta = settings["theta"]
            crossings.clear()
            energies.clear()

        elif symbol == pyglet.window.key.SPACE:
            if not stopped:
                pyglet.clock.unschedule(update)
                stopped = True
            else:
                pyglet.clock.schedule_interval(update, PHYSC_DT)
                stopped = False

    pyglet.clock.schedule_interval(update, PHYSC_DT)
    pyglet.app.run()

if __name__ == "__main__":
    main()