from conf_game import PIPE_GAP, SCREEN_HEIGHT, random
from pipe import Pipe


def is_off_screen(sprite):
    return sprite.rect.right < 0


def get_random_pipes(xpos):
    size = random.randint(150, 320)
    pipe_bottom = Pipe(False, xpos, size)
    pipe_top = Pipe(True, xpos, SCREEN_HEIGHT - size - PIPE_GAP)
    return pipe_bottom, pipe_top
