from assets.settings import *
from assets.sprites import *
from assets.scenes import *

class Map:
    def __init__(self, filename, game):
        tmx = load_pygame(path.join(PATH, filename))
        for layer in tmx.layers:
            if hasattr(layer, 'data'):
                for x, y, surf in layer.tiles():
                    pos = x * TILESIZE * SCALE, y * TILESIZE * SCALE
                    if layer.name == 'walls':
                        Wall(game, pos, surf)
                    if layer.name == 'background':
                        Background(game, pos, surf)
        for object in tmx.objects:
            pos = object.x * SCALE, object.y * SCALE
            size = object.width * SCALE, object.height *SCALE
            if object.name == 'player':
                game.player = Player(game, (*pos, *size))
            if object.name == 'final_area':
                game.final_area = Final_Area(game, (*pos, *size))
            if object.name == 'circle':
                circle = Circles(game, (*pos, *size), object.type, object.properties)
                game.circles.append(circle)
            if object.name == 'checkpoint':
                game.checkpoints.append(Checkpoint(game, (*pos, *size)))