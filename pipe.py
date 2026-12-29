from conf_game import (
    GAME_SPEED,
    PIPE_HEIGHT,
    PIPE_WIDTH,
    SCREEN_HEIGHT,
    asset_path,
    pygame,
)

_PIPE_BASE = None
_PIPE_FLIPPED = None


def _load_pipe_images():
    global _PIPE_BASE, _PIPE_FLIPPED
    if _PIPE_BASE is None:
        raw = pygame.image.load(
            asset_path("sprites", "pipe-green.png")
        ).convert_alpha()
        _PIPE_BASE = pygame.transform.scale(raw, (PIPE_WIDTH, PIPE_HEIGHT))
        _PIPE_FLIPPED = pygame.transform.flip(_PIPE_BASE, False, True)
    return _PIPE_BASE, _PIPE_FLIPPED


class Pipe(pygame.sprite.Sprite):

    def __init__(self, inverted, xpos, ysize):
        super().__init__()
        base_img, flipped_img = _load_pipe_images()

        self.inverted = inverted
        self.passed = False
        self.image = flipped_img if inverted else base_img
        self.rect = self.image.get_rect()
        self.rect.x = xpos

        if inverted:
            self.rect.y = -(self.rect.height - ysize)
        else:
            self.rect.y = SCREEN_HEIGHT - ysize

        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        self.rect.x -= GAME_SPEED
