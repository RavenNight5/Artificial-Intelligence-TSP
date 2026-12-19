from numpy.random import randint # https://numpy.org/doc/stable/reference/random/generated/numpy.random.randint.html
from numpy.random import rand    # https://numpy.org/doc/stable/reference/random/generated/numpy.random.rand.html
import random

from abstractGA import AbstractGA
import config

class BaselineGA(AbstractGA):    
        
    """ Creates a new population and returns the best individual found so far.
    self.population stores the current population 
    self.fitnesses stores the fitness of each member of the population (in the order they appear in self.population). 
    """
    def produce_new_generation(self):
    
        # calculate the new fitness and return the best individual
        self.calculate_fitness_of_population()
        return (self.best_individual, self.best_fitness)   
    
    
    """ Sum the distance between each of the cities.
    The calculate_fitness_of_population() method in AbstractGA loops through the population.
    """
    def calculate_fitness(self, chromosome):    
        cities = self.convert_chromosome_to_city_list(chromosome)   
         
        total = 0
        
        # ENTER YOUR CODE
                   
        return total 
    
           
    """ The stopping criteria.
    When this returns true, the GA will stop producing new generations.
    """
    def finished(self):
        return self.number_of_generations >= config.MAX_NUMBER_OF_GENERATIONS
    
       
    """ Convert a list of cities to a chromosome that can be used by the GA """
    def convert_city_list_to_chromosome(self, cities):        
        return cities   
        
    """ Convert a chromosome into a list of cities that can be used by fitness 
         calculation and be returned at the end.
    """
    def convert_chromosome_to_city_list(self, chromosome):
        return chromosome

