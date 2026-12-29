from conf_game import (
    GRAVITY,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    SPEED,
    asset_path,
    pygame,
)

_BIRD_IMAGES = None


def _load_bird_images():
    global _BIRD_IMAGES
    if _BIRD_IMAGES is None:
        _BIRD_IMAGES = [
            pygame.image.load(
                asset_path("sprites", "bluebird-upflap.png")
            ).convert_alpha(),
            pygame.image.load(
                asset_path("sprites", "bluebird-midflap.png")
            ).convert_alpha(),
            pygame.image.load(
                asset_path("sprites", "bluebird-downflap.png")
            ).convert_alpha(),
        ]
    return _BIRD_IMAGES


class Bird(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.images = _load_bird_images()
        self.speed = SPEED
        self.current_image = 0
        self.image = self.images[0]
        self.mask = pygame.mask.from_surface(self.image)

        self.rect = self.image.get_rect()
        self.rect.x = SCREEN_WIDTH // 6
        self.rect.y = SCREEN_HEIGHT // 2

    def update(self):
        self.current_image = (self.current_image + 1) % 3
        self.image = self.images[self.current_image]
        self.speed += GRAVITY

        self.rect.y += int(self.speed)
        if self.rect.y < 0:
            self.rect.y = 0

    def bump(self):
        self.speed = -SPEED

    def begin(self):
        self.current_image = (self.current_image + 1) % 3
        self.image = self.images[self.current_image]
