import pygame
import sys
from os import path
from pytmx.util_pygame import load_pygame
from pygame import Vector2
import neat
import math
pygame.init()

PATH = path.dirname(__file__)

TILESIZE = 18
SCALE = 3
FPS = 60

WIDTH = TILESIZE*20*SCALE
HEIGHT = TILESIZE*12*SCALE
