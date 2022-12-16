from flappyUtils import Bird
import numpy as np
import random


class Population():

    def __init__(self, size=4, brain=None) -> None:
        self.population = []
        self.size = size
        self.brain = brain
        for _ in range(self.size):
            self.population.append(Bird(brain=self.brain))
        self.saved_birds = []

    def generate_new_population(self):
        top_bird_size = int(self.size / 2)
        top_bird = self.calculate_fitness()[top_bird_size:]
        self.population.clear()
        for i in range(top_bird_size):
            rand_brid = top_bird[random.randint(0, top_bird_size - 1)]
            self.population += self.crossover(top_bird[i], rand_brid)
        self.saved_birds = []

    def calculate_fitness(self):
        sum = 0
        for bird in self.saved_birds:
            sum += bird.score

        for bird in self.saved_birds:
            bird.fitness = bird.score / sum if sum else 0
        self.saved_birds.sort(key=lambda x: x.fitness)
        return self.saved_birds

    def crossover(self, bird_1, bird_2):
        adn_bird_1 = bird_1.brain.get_adn()
        adn_bird_2 = bird_2.brain.get_adn()
        new_adn_bird_1 = np.concatenate((adn_bird_1[0], adn_bird_2[1]),
                                        axis=None)
        new_adn_bird_2 = np.concatenate((adn_bird_2[0], adn_bird_1[1]),
                                        axis=None)
        new_bird_1 = Bird(adn=new_adn_bird_1)
        new_bird_2 = Bird(adn=new_adn_bird_2)
        new_bird_1.mutate(0.1)
        new_bird_2.mutate(0.1)
        return [new_bird_1, new_bird_2]

    # def get_one_from_population(self):

    #     index = 0

    #     r = random.random()
    #     if r > 0.5:
    #         r -= self.saved_birds[index].fitness
    #         index += 1

    #     index -= 1

    #     bird = self.saved_birds[index]
    #     child = Bird(bird.brain)
    #     child.mutate(0.1)
    #     return child

    def get_birds(self):
        return self.population

    def remove(self, bird):
        if bird not in self.saved_birds:
            self.saved_birds.append(bird)
        if bird in self.population:
            self.population.remove(bird)

    def update_score(self):
        for bird in self.population:
            bird.update_score()
