from numpy.random import randint # https://numpy.org/doc/stable/reference/random/generated/numpy.random.randint.html
from numpy.random import rand    # https://numpy.org/doc/stable/reference/random/generated/numpy.random.rand.html

from abstractGA import AbstractGA
from city import City

import random  # Required for random.sample()
import config
import math
import time

# Default the models (changed by user selection in tsp.py)
current_fitness_model = "Euclidean"
current_search_model = "Simulated Annealing"
current_selection_model = "Tournament"
current_mutation_model = "Swap"
current_crossover_model = "Order"
current_stopping_criteria = "Fixed Generations"

"""A GA to solve the TSP. This class extends the AbstractGA class."""
class BaselineGA(AbstractGA):    
        
    def produce_new_generation(self):
        """ Creates a new population and returns the best individual found so far.
        self.population stores the current population 
        self.fitnesses stores the fitness of each member of the population (in the order they appear in self.population). 
        """
        new_population = []

        # iterate to build exactly config.POPULATION_SIZE individuals (step by 2)
        # for i in range(0, config.POPULATION_SIZE, 2):
        for i in range(0, len(self.population), 2):
            if current_selection_model == "Tournament":
                parent1 = self.perform_tournament_selection() 
                parent2 = self.perform_tournament_selection() 
            elif current_selection_model == "Random":
                parent1 = self.perform_random_selection()
                parent2 = self.perform_random_selection()
            elif current_selection_model == "Roulette Wheel":
                parent1 = self.perform_roulette_wheel_selection()
                parent2 = self.perform_roulette_wheel_selection()
            else:
                parent1 = self.perform_tournament_selection() 
                parent2 = self.perform_tournament_selection() 
            
            if current_crossover_model == "Order":
                child1, child2 = self.perform_crossover(parent1, parent2)
            elif current_crossover_model == "Two-Point":
                child1, child2 = self.perform_two_point_crossover(parent1, parent2)
            else:
                child1, child2 = self.perform_crossover(parent1, parent2)
            
            if current_mutation_model == "Swap":
                child1 = self.perform_mutation(child1)    
                child2 = self.perform_mutation(child2)
            elif current_mutation_model == "Flip":
                child1 = self.perform_flip_mutation(child1)    
                child2 = self.perform_flip_mutation(child2)
            else:
                child1 = self.perform_mutation(child1)    
                child2 = self.perform_mutation(child2)

            if current_search_model == "Simulated Annealing":
                child1 = self.simulated_annealing_search(child1)
                child2 = self.simulated_annealing_search(child2)
                    
            new_population.append(child1)
            new_population.append(child2)

        # Ensure new_population has config.POPULATION_SIZE members
        if len(new_population) > config.POPULATION_SIZE:
            new_population = new_population[:config.POPULATION_SIZE]
        elif len(new_population) < config.POPULATION_SIZE:
            # Fill any missing individuals by using self.population and picking random individuals
            source = new_population if new_population else self.population

            while len(new_population) < config.POPULATION_SIZE:
                new_population.append(random.choice(source))

        # Replace population with fixed-size new population
        self.population = new_population
        self.calculate_fitness_of_population()

        return (self.best_individual, self.best_fitness)
    
    
    def calculate_fitness(self, chromosome):    
        """ Sum the distance between each of the cities """
        cities = self.convert_chromosome_to_city_list(chromosome)  # chromosome = [<City name:c, pose:[2,5]>, <City name:e, pose:[4,5]>, ... ]
         
        total = 0

        # Calculate total distance of the path
        if current_fitness_model == "Euclidean":
            for i in range(len(cities)):
                if i < len(cities) - 1:
                    total += City.distance_to(cities[i], cities[i + 1])
                else:
                    total += City.distance_to(cities[i], cities[0])
        elif current_fitness_model == "Manhattan":
            for i in range(len(cities)):
                if i < len(cities) - 1:
                    total += City.manhattan_distance_to(cities[i], cities[i + 1])
                else:
                    total += City.manhattan_distance_to(cities[i], cities[0])
        elif current_fitness_model == "Cosine":
            for i in range(len(cities)):
                if i < len(cities) - 1:
                    total += City.cosine_distance_to(cities[i], cities[i + 1])
                else:
                    total += City.cosine_distance_to(cities[i], cities[0])
        else:
            for i in range(len(cities)):
                if i < len(cities) - 1:
                    total += City.distance_to(cities[i], cities[i + 1])
                else:
                    total += City.distance_to(cities[i], cities[0])
        
        print("Calculating " + current_fitness_model + " fitness...")

        return total
    

    def perform_tournament_selection(self, k=3):
        """ Return the best individual from k randomly selected individuals in the population """       
        individuals_indexes = random.sample(range(0, len(self.population)), k)
        selected_index = individuals_indexes[0]

        print("Performing Tournament selection...")

        if k > 1:
            for index in individuals_indexes[1:]:
                # Check if the individual is better than the current selected_index
                if self.fitnesses[index] < self.fitnesses[selected_index]:
                    selected_index = index
                    
        return self.population[selected_index]


    def perform_random_selection(self):
        """ Return a random individual from the population """
        print("Performing Random selection...")

        random_index = random.randrange(len(self.population))

        return self.population[random_index]


    def perform_roulette_wheel_selection(self):
        """ Select an individual using Roulette Wheel selection """
        total_fitness = sum(self.fitnesses)
        pick = random.uniform(0, total_fitness)

        current = 0

        print("Performing Roulette Wheel selection...")

        for i in range(len(self.population)):
            current += self.fitnesses[i]
            if current > pick:
                return self.population[i]
            
        return self.population[-1]


    def perform_crossover(self, parent1, parent2): 
        """ Perform crossover between two parents to produce two children """

        if rand() < config.CROSSOVER_RATE:
            print("Performing order crossover...")

            n = len(parent1)
            if n < 2:
                return [parent1.copy(), parent2.copy()]

            # Pick two cut points (ensure pt1 < pt2)
            pt1 = random.randrange(0, n - 1)
            pt2 = random.randrange(pt1 + 1, n)

            def order_crossover(pA, pB):
                child = [None] * n
                # Copy the slice from pA
                child[pt1:pt2] = pA[pt1:pt2]

                # Fill remaining positions with cities from pB in order
                b_idx = pt2
                c_idx = pt2

                while None in child:
                    city = pB[b_idx % n]
                    if city not in child:
                        child[c_idx % n] = city
                        c_idx += 1
                    b_idx += 1

                return child

            child1 = order_crossover(parent1, parent2)
            child2 = order_crossover(parent2, parent1)

            return [child1, child2]
        
        else:

            return [parent1.copy(), parent2.copy()]
    

    def perform_two_point_crossover(self, parent1, parent2):
        """ Perform two-point crossover between two parents to produce two children """

        if rand() < config.CROSSOVER_RATE:
            print("Performing two-point crossover...")

            n = len(parent1)
            if n < 2:
                return [parent1.copy(), parent2.copy()]

            # Pick two cut points (ensure pt1 < pt2)
            pt1 = random.randrange(0, n - 1)
            pt2 = random.randrange(pt1 + 1, n)

            def two_point_crossover(pA, pB):
                child = [None] * n
                child[pt1:pt2] = pA[pt1:pt2]

                b_idx = pt2
                c_idx = pt2
                while None in child:
                    city = pB[b_idx % n]
                    if city not in child:
                        child[c_idx % n] = city
                        c_idx += 1
                    b_idx += 1

                return child

            child1 = two_point_crossover(parent1, parent2)
            child2 = two_point_crossover(parent2, parent1)

            return [child1, child2]
       
        else:

            return [parent1.copy(), parent2.copy()]
    

    def perform_mutation(self, chromosome):
        """ Perform swap mutation on the chromosome """

        mutated_chromosome = chromosome.copy()
        mutation_count = 0  # Cap number of mutations to avoid excessive changes (see config.py for MAX_MUTATIONS_PER_INDIVIDUAL)

        for i in range(len(mutated_chromosome)):
            if rand() < config.MUTATION_RATE and mutation_count < config.MAX_MUTATIONS_PER_INDIVIDUAL:
                print("Performing default mutation...")
                
                rand_index = random.randrange(len(mutated_chromosome))
                
                # Make sure the new index is different to the current one
                while rand_index == i: 
                    rand_index = random.randrange(len(mutated_chromosome))
                
                # Swap chromosomes by using multiple assignment
                mutated_chromosome[i], mutated_chromosome[rand_index] = mutated_chromosome[rand_index], mutated_chromosome[i]

                mutation_count += 1

        return mutated_chromosome
    

    def perform_flip_mutation(self, chromosome):
        """ Perform flip mutation on the chromosome """

        mutated_chromosome = chromosome.copy()
        mutation_count = 0

        for i in range(len(mutated_chromosome) - 1):
            if rand() < config.MUTATION_RATE and mutation_count < config.MAX_MUTATIONS_PER_INDIVIDUAL:
                print("Performing flip mutation...")

                # Flip the segment between position i and i+1
                mutated_chromosome[i:i+2] = reversed(mutated_chromosome[i:i+2])

                mutation_count += 1

        return mutated_chromosome


    # Search method for different fitness model

    def simulated_annealing_search(self, chromosome, initial_temp=1.0, cooling_rate=0.995, iterations=100):
        """ Simple simulated annealing search. Neighbor = swap two cities. Lower fitness (distance) is better.
            Returns an improved chromosome (or the original if no improvements accepted).
        """
        current = chromosome.copy()
        current_fit = self.calculate_fitness(current)

        temp = initial_temp

        for i in range(iterations):
            # generate neighbor by swapping two positions
            a = random.randrange(len(current))
            b = random.randrange(len(current))

            if a == b:
                continue

            neighbor = current.copy()
            neighbor[a], neighbor[b] = neighbor[b], neighbor[a]
            neighbor_fit = self.calculate_fitness(neighbor)
            delta = neighbor_fit - current_fit  # positive -> worse (we minimize)

            # accept if better or with Metropolis probability
            if delta < 0 or rand() < math.exp(-delta / (temp + 1e-12)):
                print("Performing simulated annealing search...")
                current, current_fit = neighbor, neighbor_fit
            temp *= cooling_rate

            if temp <= 1e-12:
                break

        return current
    
    
    def finished(self):
        """ The stopping criteria. When this returns true, the GA will stop producing new generations"""
        
        if current_stopping_criteria == "Fixed Generations":
            return self.number_of_generations >= config.MAX_NUMBER_OF_GENERATIONS
        
        elif current_stopping_criteria == "Convergence":
            # Check if all fitnesses are the same within a tolerance range, if they are then the GA has likely come to an optimal solution.
            # With only this modification to the GA, the time taken to reach a stopping point typically ranges between 4 and 15 seconds.
            tolerance = 1e-6
            first_fitness = self.fitnesses[0]

            for fitness in self.fitnesses[1:]:
                if fitness - first_fitness > tolerance:
                    return False
                
            return True
        
        elif current_stopping_criteria == "Time":
            if not hasattr(self, 'start_time'):
                self.start_time = time.time()

            elapsed_time = time.time() - self.start_time
            return elapsed_time >= config.MAX_GENERATION_TIME
        
        else:
            print("Unknown stopping criteria. Defaulting to config.MAX_NUMBER_OF_GENERATIONS.")
            return self.number_of_generations >= config.MAX_NUMBER_OF_GENERATIONS

    
    def convert_city_list_to_chromosome(self, cities):        
        """ Convert a list of cities to a chromosome that can be used by the GA """
        return cities   
        
    def convert_chromosome_to_city_list(self, chromosome):
        """ convert a chromosome into a list of cities that can be used by fitness calculation and be returned at the end """
        return chromosome
    

    # Methods to update and return current models (used in tsp.py when selecting models from menu)

    def update_fitness_model(model):
        global current_fitness_model
        current_fitness_model = model
    
    def return_fitness_model():
        return current_fitness_model


    def update_search_model(model):
        global current_search_model
        current_search_model = model
    
    def return_search_model():
        return current_search_model
    

    def update_selection_model(model):
        global current_selection_model
        current_selection_model = model
    
    def return_selection_model():
        return current_selection_model
    

    def update_mutation_model(model):
        global current_mutation_model
        current_mutation_model = model
    
    def return_mutation_model():
        return current_mutation_model
    

    def update_crossover_model(model):
        global current_crossover_model
        current_crossover_model = model
    
    def return_crossover_model():
        return current_crossover_model
    

    def update_stopping_criteria(criteria):
        global current_stopping_criteria
        current_stopping_criteria = criteria
    
    def return_stopping_criteria():
        return current_stopping_criteria

