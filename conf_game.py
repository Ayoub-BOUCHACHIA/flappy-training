import os
import random
import pygame

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def asset_path(*parts):
    return os.path.join(BASE_DIR, "assets", *parts)


# Game dimensions and physics
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 20
GRAVITY = 2.5
GAME_SPEED = 15
FPS = 30

GROUND_WIDTH = 2 * SCREEN_WIDTH
GROUND_HEIGHT = 100

PIPE_WIDTH = 80
PIPE_HEIGHT = 500
PIPE_GAP = 150
PIPE_SPACING = 320

wing = asset_path("audio", "wing.wav")
hit = asset_path("audio", "hit.wav")
config_path = asset_path("conf-flappy.txt")
winner_path = os.path.join(BASE_DIR, "winner.pkl")

pygame.init()
try:
    pygame.mixer.init()
except pygame.error:
    pass

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird - NEAT AI")

BACKGROUND = pygame.image.load(asset_path("sprites", "background-day.png")).convert()
BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT))
BEGIN_IMAGE = pygame.image.load(asset_path("sprites", "message.png")).convert_alpha()
HUD_FONT = pygame.font.SysFont("arial", 22, bold=True)
