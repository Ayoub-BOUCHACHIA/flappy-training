import pygame, random, time
from pygame.locals import *
from flappyUtils import *

TOTAL = 100

class Game():
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDHT, SCREEN_HEIGHT))
        pygame.display.set_caption('Flappy Bird')

        self.BACKGROUND = pygame.image.load('assets/sprites/background-day.png')
        self.BACKGROUND = pygame.transform.scale(self.BACKGROUND, (SCREEN_WIDHT, SCREEN_HEIGHT))
        self.BEGIN_IMAGE = pygame.image.load('assets/sprites/message.png').convert_alpha()

        self.bird_group = pygame.sprite.Group()
        self.birds = []
        for i in range(TOTAL):
            bird = Bird()
            self.birds.append(bird)
            self.bird_group.add(bird)

        self.ground_group = pygame.sprite.Group()
        
        for i in range (2):
            ground = Ground(GROUND_WIDHT * i)
            self.ground_group.add(ground)

        self.pipe_group = pygame.sprite.Group()
        for i in range (2):
            pipes = self.get_random_pipes(SCREEN_WIDHT * i + 800)
            self.pipe_group.add(pipes[0])
            self.pipe_group.add(pipes[1])
        
    def is_off_screen(self, sprite):
        return sprite.rect[0] < -(sprite.rect[2])

    def get_random_pipes(self, xpos):
        size = random.randint(100, 300)
        pipe = Pipe(False, xpos, size)
        pipe_inverted = Pipe(True, xpos, SCREEN_HEIGHT - size - PIPE_GAP)
        return pipe, pipe_inverted

    def lunsh_flappy_game(self):
        
        clock = pygame.time.Clock()

        while True:
            clock.tick(15)
            self.screen.blit(self.BACKGROUND, (0, 0))

            if self.is_off_screen(self.ground_group.sprites()[0]):
                self.ground_group.remove(self.ground_group.sprites()[0])

                new_ground = Ground(GROUND_WIDHT - 20)
                self.ground_group.add(new_ground)

            if self.is_off_screen(self.pipe_group.sprites()[0]):
                self.pipe_group.remove(self.pipe_group.sprites()[0])
                self.pipe_group.remove(self.pipe_group.sprites()[0])

                pipes = self.get_random_pipes(SCREEN_WIDHT * 2)

                self.pipe_group.add(pipes[0])
                self.pipe_group.add(pipes[1])

            for bird in self.birds:
                play = bird.think(list(self.pipe_group))
                if play:
                    pygame.mixer.music.load(wing)
                    pygame.mixer.music.play()

            self.bird_group.update()
            self.ground_group.update()
            self.pipe_group.update()

            self.bird_group.draw(self.screen)
            self.pipe_group.draw(self.screen)
            self.ground_group.draw(self.screen)

            pygame.display.update()

            if (
                pygame.sprite.groupcollide(self.bird_group, self.ground_group, False, False, pygame.sprite.collide_mask) 
                or
                pygame.sprite.groupcollide(self.bird_group, self.pipe_group, False, False, pygame.sprite.collide_mask)
            ):
                pygame.mixer.music.load(hit)
                pygame.mixer.music.play()
                time.sleep(1)
                return