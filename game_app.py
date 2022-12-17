from conf_game import *
from utils import get_random_pipes, is_off_screen
from ground import Ground
from bird import Bird

import neat


def main(genomes, config):
    # global generations
    # generations += 1
    nets = []
    ge = []
    bird_group = pygame.sprite.Group()

    # setting neural network for genome, using _, g as 'genomes' is a tuple that has the genome id as well as the genome object
    for _, g in genomes:
        net = neat.nn.FeedForwardNetwork.create(g, config)
        nets.append(net)
        bird_group.add(Bird())
        g.fitness = 0
        ge.append(g)

    ground_group = pygame.sprite.Group()

    for i in range(2):
        ground = Ground(GROUND_WIDHT * i)
        ground_group.add(ground)

    pipe_group = pygame.sprite.Group()

    for i in range(1):
        pipes = get_random_pipes(SCREEN_WIDHT * i + 800)
        pipe_group.add(pipes[0])
        pipe_group.add(pipes[1])

    clock = pygame.time.Clock()

    np_p = 1
    while True and len(bird_group.sprites()):

        clock.tick(15)

        index_of_bird = 0
        for bird in bird_group.sprites():
            # adding fitness since it has come to this level, also giving such little fitness value because the for loop will run 60 times a second so every second our bird stays alive, it will give it some fitness point, so this encourages the bird to stay alive
            ge[index_of_bird].fitness += 0.2

            output = nets[index_of_bird].activate(
                (bird.rect[1],
                 abs(bird.rect[1] - pipe_group.sprites()[0].rect[1]),
                 abs(bird.rect[1] - pipe_group.sprites()[1].rect[1])))
            # if output of the neural network is > 0, we will make the bird jump ( > 0 was figured out by trial and error)
            if output[0] > 0:
                bird.bump()
                pygame.mixer.music.load(wing)
                pygame.mixer.music.play()

            index_of_bird += 1

        screen.blit(BACKGROUND, (0, 0))

        if is_off_screen(ground_group.sprites()[0]):
            ground_group.remove(ground_group.sprites()[0])

            new_ground = Ground(GROUND_WIDHT - 20)
            ground_group.add(new_ground)

        if is_off_screen(pipe_group.sprites()[0]):
            pipe_group.remove(pipe_group.sprites()[0])
            pipe_group.remove(pipe_group.sprites()[0])

            pipes = get_random_pipes(SCREEN_WIDHT * 2)

            pipe_group.add(pipes[0])
            pipe_group.add(pipes[1])
            np_p += 1

        bird_group.update()
        ground_group.update()
        pipe_group.update()

        bird_group.draw(screen)
        pipe_group.draw(screen)
        ground_group.draw(screen)

        pygame.display.update()

        birds_c_ground = pygame.sprite.groupcollide(bird_group, ground_group,
                                                    False, False,
                                                    pygame.sprite.collide_mask)
        birds_c_pipes = pygame.sprite.groupcollide(bird_group, pipe_group,
                                                   False, False,
                                                   pygame.sprite.collide_mask)
        # checks if the bird hits the ground or goes above the screen and avoids the pipe
        for bird in set(
                list(birds_c_ground.keys()) + list(birds_c_pipes.keys())):

            ge[bird_group.sprites().index(bird)].fitness -= 1

            # mutate the bird if it hits the ground
            nets.pop(bird_group.sprites().index(bird))
            ge.pop(bird_group.sprites().index(bird))
            bird_group.remove(bird)

        for g in ge:
            g.fitness += 4

        # if (pygame.sprite.groupcollide(bird_group, ground_group, False, False, pygame.sprite.collide_mask) or
        #         pygame.sprite.groupcollide(bird_group, pipe_group, False, False, pygame.sprite.collide_mask)):
        #     pygame.mixer.music.load(hit)
        #     pygame.mixer.music.play()
        #     time.sleep(1)
        #     break


def run(config_path):
    config = neat.config.Config(neat.DefaultGenome, neat.DefaultReproduction,
                                neat.DefaultSpeciesSet, neat.DefaultStagnation,
                                config_path)

    p = neat.Population(config)
    # now we will add stats reporters which will give us some outputs in the console where we will see the detailed statistics of each generation and the fitness etc.
    p.add_reporter(neat.StdOutReporter(True))
    stats = neat.StatisticsReporter()
    p.add_reporter(stats)

    winner = p.run(main, 100)
