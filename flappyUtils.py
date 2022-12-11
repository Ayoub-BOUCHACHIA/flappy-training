import pygame
from neuralnetwork import NeuralNtwork

#VARIABLES
SCREEN_WIDHT = 400
SCREEN_HEIGHT = 600
SPEED = 20
GRAVITY = 2.5
GAME_SPEED = 15

GROUND_WIDHT = 2 * SCREEN_WIDHT
GROUND_HEIGHT = 100

PIPE_WIDHT = 80
PIPE_HEIGHT = 500

PIPE_GAP = 150

wing = 'assets/audio/wing.wav'
hit = 'assets/audio/hit.wav'

pygame.mixer.init()


class Bird(pygame.sprite.Sprite):
    number_of_birds = 0

    def __init__(self, brain=None, adn=None):
        Bird.number_of_birds += 1
        pygame.sprite.Sprite.__init__(self)
        self.id = Bird.number_of_birds
        self.images = [
            pygame.image.load(
                'assets/sprites/bluebird-upflap.png').convert_alpha(),
            pygame.image.load(
                'assets/sprites/bluebird-midflap.png').convert_alpha(),
            pygame.image.load(
                'assets/sprites/bluebird-downflap.png').convert_alpha()
        ]

        self.speed = SPEED

        self.current_image = 0
        self.image = pygame.image.load(
            'assets/sprites/bluebird-upflap.png').convert_alpha()
        self.mask = pygame.mask.from_surface(self.image)

        self.rect = self.image.get_rect()
        self.rect[0] = SCREEN_WIDHT / 6
        self.rect[1] = SCREEN_HEIGHT / 2
        if brain:
            self.brain = brain.copy()
        elif adn is not None:
            self.brain = NeuralNtwork(weights=adn)
        else:
            self.brain = NeuralNtwork()

        self.score = 0
        self.fitness = 0

    def __str__(self) -> str:
        return f'bird ({self.id})'

    def update(self):
        self.current_image = (self.current_image + 1) % 3
        self.image = self.images[self.current_image]
        self.speed += GRAVITY

        #UPDATE HEIGHT
        self.rect[1] += self.speed
        if self.rect[1] < 0:
            self.rect[1] = 0

    def think(self, pipes):
        closest = pipes[0]
        closest_2 = None
        closestD = self.rect[0] - closest.rect[0]
        for i in range(1, len(pipes)):
            distance = self.rect[0] - pipes[i].rect[0]
            if distance >= 0 and distance < closestD:
                closest = pipes[i]
                closestD = distance
            if pipes[i].rect[1] != closest.rect[1] and pipes[i].rect[
                    0] == closest.rect[0]:
                closest_2 = pipes[i]

        input = [
            self.rect[1] / SCREEN_HEIGHT,
            closest.rect[0] / SCREEN_WIDHT,
            closest.rect[1] / SCREEN_HEIGHT,
            closest_2.rect[1] / SCREEN_HEIGHT,
        ]

        output = self.brain.predict(input)
        if output > 0.5:
            self.bump()
            return True
        return False

    def bump(self):
        self.speed = -SPEED

    def begin(self):
        self.current_image = (self.current_image + 1) % 3
        self.image = self.images[self.current_image]

    def update_score(self):
        self.score += 1

    def mutate(self, rate):
        self.brain.mutate(rate)


class Pipe(pygame.sprite.Sprite):

    def __init__(self, inverted, xpos, ysize):
        pygame.sprite.Sprite.__init__(self)

        self.image = pygame.image.load(
            'assets/sprites/pipe-green.png').convert_alpha()
        self.image = pygame.transform.scale(self.image,
                                            (PIPE_WIDHT, PIPE_HEIGHT))

        self.ysize = ysize
        self.rect = self.image.get_rect()
        self.rect[0] = xpos

        if inverted:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect[1] = -(self.rect[3] - ysize)
        else:
            self.rect[1] = SCREEN_HEIGHT - ysize

        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        self.rect[0] -= GAME_SPEED


class Ground(pygame.sprite.Sprite):

    def __init__(self, xpos):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(
            'assets/sprites/base.png').convert_alpha()
        self.image = pygame.transform.scale(self.image,
                                            (GROUND_WIDHT, GROUND_HEIGHT))

        self.mask = pygame.mask.from_surface(self.image)

        self.rect = self.image.get_rect()
        self.rect[0] = xpos
        self.rect[1] = SCREEN_HEIGHT - GROUND_HEIGHT

    def update(self):
        self.rect[0] -= GAME_SPEED
