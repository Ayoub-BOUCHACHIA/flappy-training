from flappyUtils import Bird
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
        self.calculate_fitness()
        self.population.clear()
        for _ in range(self.size):
            self.population.append(self.get_one_from_population())
        self.saved_birds = []

    def calculate_fitness(self):
        sum = 0
        for bird in self.saved_birds:
            sum += bird.score

        for bird in self.saved_birds:
            bird.fitness = bird.score / sum

    def get_one_from_population(self):

        index = 0

        r = random.random()
        if r > 0.5:
            r -= self.saved_birds[index].fitness
            index += 1

        index -= 1

        bird = self.saved_birds[index]
        child = Bird(bird.brain)
        child.mutate(0.1)
        return child

    def get_birds(self):
        return self.population

    def remove(self, bird):
        self.saved_birds.append(bird)
        self.population.remove(bird)

    def update_score(self):
        for bird in self.population:
            bird.update_score()
