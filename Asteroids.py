import pyglet
import random
import math
from pyglet.window import key


WIDTH= 900  # PIXELŮ
HEIGHT = 600
stisknute_klavesy = set()
ACCELERATION = 100
ROT_SPEED= 4

batch = pyglet.graphics.Batch()
objects = []

class SpaceObject():
    pass

class Spaceship():


    def __init__(self):
        self.x = WIDTH / 2
        self.y = HEIGHT / 2
        self.rotation = 0
        self.rot_max = 4
        self.x_speed = 0
        self.y_speed =  0
        image = pyglet.image.load("lod2.png")
        image.anchor_x = image.width // 2
        image.anchor_y = image.height // 2

        self.sprite = pyglet.sprite.Sprite(image, x=self.x, y=self.y, batch=batch)
        self.sprite.update(scale=0.05)

    def tick(self,dt):

        """poloha"""

        self.x = self.x + dt * self.x_speed
        self.y = self.y + dt * self.y_speed

        if ('nahoru',0) in stisknute_klavesy:
            self.x_speed += dt * ACCELERATION * math.cos(self.rotation)
            self.y_speed += dt * ACCELERATION * math.sin(self.rotation)
        if ('dolu',0) in stisknute_klavesy:
            self.x_speed -= dt * ACCELERATION * math.cos(self.rotation)
            self.y_speed -= dt * ACCELERATION * math.sin(self.rotation)
        if ('doleva',0) in stisknute_klavesy:
            self.rotation = self.rotation + dt * self.rot_max
        if ('doprava',0) in stisknute_klavesy:
            self.rotation = self.rotation + dt * -(self.rot_max)

        self.sprite.rotation = 90 - math.degrees(self.rotation)
        self.sprite.x = self.x
        self.sprite.y = self.y
def stisk_klavesy(symbol, modifikatory):
    if symbol == key.W:
        stisknute_klavesy.add(('nahoru', 0))
    if symbol == key.S:
        stisknute_klavesy.add(('dolu', 0))
    if symbol == key.A:
        stisknute_klavesy.add(('doleva', 0))
    if symbol == key.D:
        stisknute_klavesy.add(('doprava', 0))


def pusteni_klavesy(symbol, modifikatory):
    if symbol == key.W:
        stisknute_klavesy.discard(('nahoru', 0))
    if symbol == key.S:
        stisknute_klavesy.discard(('dolu', 0))
    if symbol == key.A:
        stisknute_klavesy.discard(('doleva', 0))
    if symbol == key.D:
        stisknute_klavesy.discard(('doprava', 0))

def update(dt):
    for obj in objects:
        obj.tick(dt)

def draw():
    window.clear()
    batch.draw()



window = pyglet.window.Window(WIDTH, HEIGHT)

lod = Spaceship()
objects.append(lod)




window.push_handlers(on_draw=draw,
                     on_key_press=stisk_klavesy,
                     on_key_release=pusteni_klavesy,
                     )
pyglet.clock.schedule(update)
pyglet.app.run()