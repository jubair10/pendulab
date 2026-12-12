import pyglet
from physics import update_physics, get_position_velocity, reset_physics, settings



# settings

SCALE = 60

PIVOT = (400, 500)

fps=120

window = pyglet.window.Window(
    800, 600, "Pendulab",
    resizable=True
)



batch = pyglet.graphics.Batch()

rod = pyglet.shapes.Line(
    *PIVOT, *PIVOT,
    thickness=5, color=(255, 100, 100, 255),
    batch=batch
)

bob = pyglet.shapes.Circle(
    *PIVOT, radius=20,
    color=(100, 255, 100, 255),
    batch=batch
)

# Initialize and Update physics
reset_physics()


def update(dt):
    update_physics(dt)
    
    (x, y), _ = get_position_velocity()
    bx, by = PIVOT[0] + x * SCALE, PIVOT[1] + y * SCALE
    rod.x2, rod.y2 = bx, by
    bob.x, bob.y = bx, by

pyglet.clock.schedule_interval(update, 1/fps)

@window.event
def on_draw():
    window.clear()
    batch.draw()


def main() -> None:
    pyglet.app.run()

main()