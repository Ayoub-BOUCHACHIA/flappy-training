import pygame, random, time
from pygame.locals import *
from flappyUtils import *
from population import Population

TOTAL = 50


class Game():

    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDHT, SCREEN_HEIGHT))
        pygame.display.set_caption('Flappy Bird')

        self.BACKGROUND = pygame.image.load(
            'assets/sprites/background-day.png')
        self.BACKGROUND = pygame.transform.scale(self.BACKGROUND,
                                                 (SCREEN_WIDHT, SCREEN_HEIGHT))
        self.BEGIN_IMAGE = pygame.image.load(
            'assets/sprites/message.png').convert_alpha()

        self.ground_group = pygame.sprite.Group()

        for i in range(2):
            ground = Ground(GROUND_WIDHT * i)
            self.ground_group.add(ground)

        self.population = Population(size=TOTAL)

    def is_off_screen(self, sprite):
        return sprite.rect[0] < -(sprite.rect[2])

    def get_random_pipes(self, xpos):
        size = random.randint(100, 300)
        pipe = Pipe(False, xpos, size)
        pipe_inverted = Pipe(True, xpos, SCREEN_HEIGHT - size - PIPE_GAP)
        return pipe, pipe_inverted

    def __init(self, epoch=0):
        if epoch:
            self.population.generate_new_population()

        self.bird_group = pygame.sprite.Group()

        for bird in self.population.get_birds():
            self.bird_group.add(bird)

        self.pipe_group = pygame.sprite.Group()
        for i in range(2):
            pipes = self.get_random_pipes(SCREEN_WIDHT * i + 800)
            self.pipe_group.add(pipes[0])
            self.pipe_group.add(pipes[1])

    def lunsh_flappy_game(self, epoch=1000):
        for i in range(epoch):
            self.__init(i)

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

                for bird in self.population.get_birds():
                    bird.think(list(self.pipe_group))

                self.bird_group.update()
                self.ground_group.update()
                self.pipe_group.update()

                self.bird_group.draw(self.screen)
                self.pipe_group.draw(self.screen)
                self.ground_group.draw(self.screen)

                pygame.display.update()

                bird_c_ground = pygame.sprite.groupcollide(
                    self.bird_group, self.ground_group, False, False,
                    pygame.sprite.collide_mask)
                bird_c_pipe = pygame.sprite.groupcollide(
                    self.bird_group, self.pipe_group, False, False,
                    pygame.sprite.collide_mask)

                for brid in bird_c_ground.keys():
                    self.bird_group.remove(brid)
                    self.population.remove(brid)

                for brid in bird_c_pipe.keys():
                    self.bird_group.remove(brid)
                    self.population.remove(brid)
                self.population.update_score()
                if not self.population.get_birds():
                    time.sleep(1)
                    break
