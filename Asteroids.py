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
    def __init__(self):
        self.x = 0
        self.y = 0
        self.rotation = 0
        self.rot_max = 4
        self.x_speed = 0
        self.y_speed = 0
        self.radius = 20
        objects.append(self)
    def tick(self, dt):
        """poloha"""
        self.x = self.x + dt * self.x_speed
        self.y = self.y + dt * self.y_speed

        self.sprite.rotation = 90 - math.degrees(self.rotation)
        self.sprite.x = self.x
        self.sprite.y = self.y
    def delete(self):
        if self in objects:
            objects.remove(self)




class Spaceship(SpaceObject):
    def __init__(self):
        super().__init__()
        self.x = WIDTH / 2
        self.y = HEIGHT / 2
        self.radius = 20
        image = pyglet.image.load("lod2.png")
        image.anchor_x = image.width // 2
        image.anchor_y = image.height // 2

        self.sprite = pyglet.sprite.Sprite(image, x=self.x, y=self.y, batch=batch)
        self.sprite.update(scale=0.05)
        self.reloading=0

    def tick(self,dt):
        super().tick(dt)
        if self.reloading > 0:
            self.reloading = self.reloading-dt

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
        if ('mezernik',0) in stisknute_klavesy and self.reloading <= 0:
            self.reloading = 0.3
            Laser(self.x, self.y, self.x_speed, self.y_speed, self.rotation)

    def delete(self):
        super().delete()
        if self.sprite is not None:
            self.sprite.delete()
            self.sprite = None

class Asteroid(SpaceObject):
    def __init__(self):
        super().__init__()
        #random spawn
        if random.randint(0, 1):
            self.x = random.randrange(WIDTH)
            self.y = -50
            self.x_speed = random.randrange(-50,50,1)
            self.y_speed = 50
        elif random.randint(0, 1):
            self.x = -50
            self.y = random.randrange(HEIGHT)
            self.x_speed = 50
            self.y_speed = random.randrange(-50, 50, 1)
        elif random.randint(0, 1):
            self.x = random.randrange(WIDTH)
            self.y = HEIGHT + 50
            self.x_speed = random.randrange(-50, 50, 1)
            self.y_speed = -50
        else:
            self.x = WIDTH + 50
            self.y = random.randrange(HEIGHT)
            self.x_speed = -50
            self.y_speed = random.randrange(-50, 50, 1)

        image = pyglet.image.load("asteroid.png")
        image.anchor_x = image.width // 2
        image.anchor_y = image.height // 2
        self.sprite = pyglet.sprite.Sprite(image, x=self.x, y=self.y, batch=batch)
        self.sprite.update(scale=0.05)

    def tick(self, dt):
        super().tick(dt)
        self.hit_by_spaceship()
    def hit_by_spaceship(self):
       if overlaps(lod,self):
           lod.delete()

    def delete(self):
        super().delete()
        if self.sprite is not None:
            self.sprite.delete()
            self.sprite = None
class Laser(SpaceObject):
    def __init__(self, x,y,x_speed,y_speed,rotation):
        super().__init__()
        self.timeInGame=1
        self.x=x
        self.y=y
        self.rotation = rotation

        self.x_speed= x_speed + (200 * math.cos(rotation))
        self.y_speed= y_speed + (200 * math.sin(rotation))

        image = pyglet.image.load("laser.png")
        image.anchor_x = image.width // 2
        image.anchor_y = image.height // 2

        self.sprite = pyglet.sprite.Sprite(image, x=self.x, y=self.y, batch=batch)
        self.sprite.update(scale=0.05)

    def tick(self, dt):
        super().tick(dt)
        self.timeInGame = self.timeInGame - dt
        self.hit_by_laser()
        if self.timeInGame <= 0:
            self.delete()

    def hit_by_laser(self):
        for ast in objects:
            if isinstance(ast, Asteroid) and overlaps(ast, self):
                ast.delete()

def distance(a, b, wrap_size):
    """Distance in one direction (x or y)"""
    result = abs(a - b)
    if result > wrap_size / 2:
        result = wrap_size - result
    return result

def overlaps(a, b):
    """Returns true iff two space objects overlap"""
    distance_squared = (distance(a.x, b.x, window.width) ** 2 +
                        distance(a.y, b.y, window.height) ** 2)
    max_distance_squared = (a.radius + b.radius) ** 2
    return distance_squared < max_distance_squared

def stisk_klavesy(symbol, modifikatory):
    if symbol == key.W:
        stisknute_klavesy.add(('nahoru', 0))
    if symbol == key.S:
        stisknute_klavesy.add(('dolu', 0))
    if symbol == key.A:
        stisknute_klavesy.add(('doleva', 0))
    if symbol == key.D:
        stisknute_klavesy.add(('doprava', 0))
    if symbol == key.SPACE:
        stisknute_klavesy.add(('mezernik', 0))
def pusteni_klavesy(symbol, modifikatory):
    if symbol == key.W:
        stisknute_klavesy.discard(('nahoru', 0))
    if symbol == key.S:
        stisknute_klavesy.discard(('dolu', 0))
    if symbol == key.A:
        stisknute_klavesy.discard(('doleva', 0))
    if symbol == key.D:
        stisknute_klavesy.discard(('doprava', 0))
    if symbol == key.SPACE:
        stisknute_klavesy.discard(('mezernik', 0))

def update(dt):
    for obj in objects[:]:
        obj.tick(dt)

def draw():
    window.clear()
    batch.draw()


window = pyglet.window.Window(WIDTH, HEIGHT)
lod = Spaceship()
Asteroid();Asteroid();Asteroid();


window.push_handlers(on_draw=draw,
                     on_key_press=stisk_klavesy,
                     on_key_release=pusteni_klavesy,
                     )
pyglet.clock.schedule(update)
pyglet.app.run()