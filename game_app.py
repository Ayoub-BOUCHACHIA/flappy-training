import pickle
import sys
import neat

from bird import Bird
from conf_game import (
    BACKGROUND,
    FPS,
    GROUND_WIDTH,
    HUD_FONT,
    PIPE_SPACING,
    SCREEN_WIDTH,
    config_path,
    pygame,
    screen,
    winner_path,
)
from ground import Ground
from utils import get_random_pipes, is_off_screen

_generation = 0
_fps = FPS
_max_score = None


def _draw_hud(generation, score, alive):
    lines = [
        f"Gen: {generation}",
        f"Score: {score}",
        f"Alive: {alive}",
    ]
    for idx, text in enumerate(lines):
        shadow = HUD_FONT.render(text, True, (0, 0, 0))
        label = HUD_FONT.render(text, True, (255, 255, 255))
        screen.blit(shadow, (12, 12 + idx * 26))
        screen.blit(label, (10, 10 + idx * 26))


def _handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit(0)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit(0)


def _create_initial_groups():
    ground_group = pygame.sprite.Group()
    for i in range(2):
        ground_group.add(Ground(GROUND_WIDTH * i))

    pipe_group = pygame.sprite.Group()
    for i in range(2):
        pipes = get_random_pipes(SCREEN_WIDTH + 60 + PIPE_SPACING * i)
        pipe_group.add(pipes[0], pipes[1])

    return ground_group, pipe_group


def _update_world(ground_group, pipe_group):
    if is_off_screen(ground_group.sprites()[0]):
        ground_group.remove(ground_group.sprites()[0])
        last_ground = ground_group.sprites()[-1]
        ground_group.add(Ground(last_ground.rect.right))

    if is_off_screen(pipe_group.sprites()[0]):
        pipe_group.remove(pipe_group.sprites()[0])
        pipe_group.remove(pipe_group.sprites()[0])
        last_pipe = pipe_group.sprites()[-1]
        pipes = get_random_pipes(last_pipe.rect.x + PIPE_SPACING)
        pipe_group.add(pipes[0], pipes[1])


def eval_genomes(genomes, config):
    global _generation
    _generation += 1

    nets = []
    ge = []
    birds = []
    bird_group = pygame.sprite.Group()

    for _, genome in genomes:
        genome.fitness = 0.0
        nets.append(neat.nn.FeedForwardNetwork.create(genome, config))
        ge.append(genome)
        bird = Bird()
        birds.append(bird)
        bird_group.add(bird)

    ground_group, pipe_group = _create_initial_groups()
    clock = pygame.time.Clock()
    score = 0

    while birds:
        clock.tick(_fps)
        _handle_events()

        pipe_sprites = pipe_group.sprites()
        pipe_idx = 0
        if len(pipe_sprites) >= 4 and pipe_sprites[0].rect.right < birds[0].rect.left:
            pipe_idx = 2

        bottom_pipe = pipe_sprites[pipe_idx]
        top_pipe = pipe_sprites[pipe_idx + 1]

        for idx, bird in enumerate(birds):
            ge[idx].fitness += 0.1
            output = nets[idx].activate(
                (
                    bird.rect.y,
                    abs(bird.rect.y - top_pipe.rect.bottom),
                    abs(bird.rect.y - bottom_pipe.rect.top),
                )
            )
            if output[0] > 0.5:
                bird.bump()

        bird_group.update()
        ground_group.update()
        pipe_group.update()

        if not pipe_sprites[0].passed and pipe_sprites[0].rect.right < birds[0].rect.left:
            pipe_sprites[0].passed = True
            pipe_sprites[1].passed = True
            score += 1
            for genome in ge:
                genome.fitness += 5.0

        _update_world(ground_group, pipe_group)

        screen.blit(BACKGROUND, (0, 0))
        pipe_group.draw(screen)
        ground_group.draw(screen)
        bird_group.draw(screen)
        _draw_hud(_generation, score, len(birds))
        pygame.display.update()

        birds_c_ground = pygame.sprite.groupcollide(
            bird_group, ground_group, False, False, pygame.sprite.collide_mask
        )
        birds_c_pipes = pygame.sprite.groupcollide(
            bird_group, pipe_group, False, False, pygame.sprite.collide_mask
        )

        collided = set(birds_c_ground.keys()) | set(birds_c_pipes.keys())
        for bird in collided:
            idx = birds.index(bird)
            ge[idx].fitness -= 1.0
            birds.pop(idx)
            nets.pop(idx)
            ge.pop(idx)
            bird_group.remove(bird)

        if (
            not config.no_fitness_termination
            and ge
            and max(g.fitness for g in ge) >= config.fitness_threshold
        ):
            break

        if _max_score is not None and score >= _max_score:
            break


def play_winner(config_file=config_path, model_file=winner_path, fps=FPS):
    config = neat.config.Config(
        neat.DefaultGenome,
        neat.DefaultReproduction,
        neat.DefaultSpeciesSet,
        neat.DefaultStagnation,
        config_file,
    )
    try:
        with open(model_file, "rb") as f:
            winner = pickle.load(f)
    except FileNotFoundError:
        print(
            f"No saved model found at {model_file}. "
            "Run `python flappy.py` first to train and save a winning genome."
        )
        return

    net = neat.nn.FeedForwardNetwork.create(winner, config)
    bird = Bird()
    bird_group = pygame.sprite.Group(bird)
    ground_group, pipe_group = _create_initial_groups()
    clock = pygame.time.Clock()
    score = 0

    while True:
        clock.tick(fps)
        _handle_events()

        pipe_sprites = pipe_group.sprites()
        pipe_idx = 0
        if len(pipe_sprites) >= 4 and pipe_sprites[0].rect.right < bird.rect.left:
            pipe_idx = 2

        bottom_pipe = pipe_sprites[pipe_idx]
        top_pipe = pipe_sprites[pipe_idx + 1]

        output = net.activate(
            (
                bird.rect.y,
                abs(bird.rect.y - top_pipe.rect.bottom),
                abs(bird.rect.y - bottom_pipe.rect.top),
            )
        )
        if output[0] > 0.5:
            bird.bump()

        bird_group.update()
        ground_group.update()
        pipe_group.update()

        if not pipe_sprites[0].passed and pipe_sprites[0].rect.right < bird.rect.left:
            pipe_sprites[0].passed = True
            pipe_sprites[1].passed = True
            score += 1

        _update_world(ground_group, pipe_group)

        screen.blit(BACKGROUND, (0, 0))
        pipe_group.draw(screen)
        ground_group.draw(screen)
        bird_group.draw(screen)
        _draw_hud("Best", score, 1)
        pygame.display.update()

        hit_ground = pygame.sprite.groupcollide(
            bird_group, ground_group, False, False, pygame.sprite.collide_mask
        )
        hit_pipe = pygame.sprite.groupcollide(
            bird_group, pipe_group, False, False, pygame.sprite.collide_mask
        )
        if hit_ground or hit_pipe:
            break


def run(config_file=config_path, generations=50, fps=FPS, save_winner=True):
    global _generation, _fps
    _generation = 0
    _fps = fps

    config = neat.config.Config(
        neat.DefaultGenome,
        neat.DefaultReproduction,
        neat.DefaultSpeciesSet,
        neat.DefaultStagnation,
        config_file,
    )

    population = neat.Population(config)
    population.add_reporter(neat.StdOutReporter(True))
    stats = neat.StatisticsReporter()
    population.add_reporter(stats)

    winner = population.run(eval_genomes, generations)
    if save_winner and winner is not None:
        with open(winner_path, "wb") as f:
            pickle.dump(winner, f)
        print(f"\nBest genome saved to {winner_path} (fitness={winner.fitness:.2f})")
    return winner
