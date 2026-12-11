import pyglet
import numpy as np


fps=60

window = pyglet.window.Window(
    800, 600, "Pendulab",
    resizable=True
)


batch = pyglet.graphics.Batch()

rod = pyglet.shapes.Line(
    x=400, y=500, x2=400, y2=200,
    thickness=5, color=(255, 100, 100, 255),
    batch=batch
)

bob = pyglet.shapes.Circle(
    x=400, y=200, radius=20,
    color=(100, 255, 100, 255),
    batch=batch
)

angle = 0
angular_velocity = 10.0

rod_pivot = pyglet.math.Vec3(rod.x, rod.y, 0)

rod_length = np.linalg.norm(pyglet.math.Vec3(rod.x2, rod.y2, 0) - rod_pivot)

def update(dt):
    global angle
    angle += angular_velocity * dt

    rot_mat = pyglet.math.Mat3().rotate(angle)
    
    rod_pos = pyglet.math.Vec3(0, -rod_length, 0)
    rod_pos = rot_mat @ rod_pos
    end_pos = rod_pivot + rod_pos

    rod.x2 = end_pos.x
    rod.y2 = end_pos.y
    bob.x = end_pos.x
    bob.y = end_pos.y

    # print(rod_pos)
    # print(dt)

pyglet.clock.schedule_interval(update, 1/fps)

@window.event
def on_draw():
    window.clear()
    batch.draw()


def main() -> None:
    pyglet.app.run()

main()