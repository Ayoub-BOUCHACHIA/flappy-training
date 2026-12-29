from conf_game import (
    GAME_SPEED,
    GROUND_HEIGHT,
    GROUND_WIDTH,
    SCREEN_HEIGHT,
    asset_path,
    pygame,
)

_GROUND_IMAGE = None


def _load_ground_image():
    global _GROUND_IMAGE
    if _GROUND_IMAGE is None:
        raw = pygame.image.load(asset_path("sprites", "base.png")).convert_alpha()
        _GROUND_IMAGE = pygame.transform.scale(raw, (GROUND_WIDTH, GROUND_HEIGHT))
    return _GROUND_IMAGE


class Ground(pygame.sprite.Sprite):

    def __init__(self, xpos):
        super().__init__()
        self.image = _load_ground_image()
        self.mask = pygame.mask.from_surface(self.image)

        self.rect = self.image.get_rect()
        self.rect.x = xpos
        self.rect.y = SCREEN_HEIGHT - GROUND_HEIGHT

    def update(self):
        self.rect.x -= GAME_SPEED
