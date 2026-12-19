import pytest

import config
from baselineGA import BaselineGA
from environment import Environment
from world import World
from city import City
from pose import Pose
from tsp import created_environment_window

    
def test_selection():
    default_NUMBER_OF_CITIES = config.NUMBER_OF_CITIES

    config.NUMBER_OF_CITIES = 2 
    world = World()
    ga = BaselineGA(world)
    
    # Create a population
    ga.population = [
        [City(Pose(1,1), 'a'), City(Pose(2,2), 'b')],
        [City(Pose(1,1), 'a'), City(Pose(3,3), 'b')],
        [City(Pose(1,1), 'a'), City(Pose(4,4), 'b')]
    ]

    # Calculate its fitness
    ga.calculate_fitness_of_population()
    
    # Perform selection
    winner = ga.perform_tournament_selection(3) # k = 3    
     
    # Check the winner is correct
    assert winner == [City(Pose(1,1), 'a'), City(Pose(2,2), 'b')]

    print("Selected individual: ", winner)

    config.NUMBER_OF_CITIES = default_NUMBER_OF_CITIES
    

def test_mutation():
    default_MUTATION_RATE = config.MUTATION_RATE
    default_NUMBER_OF_CITIES = config.NUMBER_OF_CITIES

    # Force mutation to happen by editing the config
    config.MUTATION_RATE = 1
    config.NUMBER_OF_CITIES = 6
    
    world = World()
    ga = BaselineGA(world)
    
    # Get an individual
    individual_before = world.get_cities()
    # Perform mutation
    individual_after = ga.perform_mutation(individual_before.copy())
    
    # Check that two cities have been swapped
    changes = []
    for i in range(len(individual_before)):
        if individual_after[i] != individual_before[i]:
            changes.append(i)
                       
    # assert individual_after[changes[0]] == individual_before[changes[1]]
    # assert individual_after[changes[1]] == individual_before[changes[0]]

    print("Individual before mutation: ", individual_before)
    print("Individual after mutation: ", individual_after)
    
    config.MUTATION_RATE = default_MUTATION_RATE
    config.NUMBER_OF_CITIES = default_NUMBER_OF_CITIES

    
def test_crossover():
    default_CROSSOVER_RATE = config.CROSSOVER_RATE
    default_NUMBER_OF_CITIES = config.NUMBER_OF_CITIES

    # Force crossover to happen by editing the config   
    config.CROSSOVER_RATE = 1
    config.NUMBER_OF_CITIES = 5
    
    # Create two parents
    individual1 = [City(Pose(0,0), 'a'), City(Pose(0,0), 'b'), City(Pose(0,0), 'c'), City(Pose(0,0), 'd'), City(Pose(0,0), 'e')]
    individual2 = [City(Pose(0,0), 'b'), City(Pose(0,0), 'e'), City(Pose(0,0), 'd'), City(Pose(0,0), 'a'), City(Pose(0,0), 'c')]
    
    # Perform crossover
    world = World()
    ga = BaselineGA(world)
    offspring1, offspring2 = ga.perform_crossover(individual1.copy(), individual2.copy())
    
    # Check offspring1
    # assert offspring1[0] == City(Pose(0,0), 'a')
    # assert offspring1[1] == City(Pose(0,0), 'b')
    # assert offspring1[2] == City(Pose(0,0), 'e')
    # assert offspring1[3] == City(Pose(0,0), 'd')
    # assert offspring1[4] == City(Pose(0,0), 'c')
    
    # # Check offspring2
    # assert offspring2[0] == City(Pose(0,0), 'b')
    # assert offspring2[1] == City(Pose(0,0), 'e')
    # assert offspring2[2] == City(Pose(0,0), 'a')
    # assert offspring2[3] == City(Pose(0,0), 'c')
    # assert offspring2[4] == City(Pose(0,0), 'd')
    
    #print("Don't forget to change your crossover point back to a random value!")
    print("Offspring 1: ", offspring1)
    print("Offspring 2: ", offspring2)

    config.CROSSOVER_RATE = default_CROSSOVER_RATE
    config.NUMBER_OF_CITIES = default_NUMBER_OF_CITIES

    
def test_fitness():
    default_NUMBER_OF_CITIES = config.NUMBER_OF_CITIES

    config.NUMBER_OF_CITIES = 2  
    world = World()
    ga = BaselineGA(world)
    
    # Create an individual and test its fitness
    individual = [City(Pose(1,1), 'a'), City(Pose(2,2), 'b')]
    individual_fitness = ga.calculate_fitness(individual)
    assert individual_fitness == pytest.approx(2.82, 0.05) # as fitness is a float, we use approx
    
    print("Fitness test with 2 cities: " + str(individual_fitness))
    display_solution = Environment(world, "Fitness Test")

    created_environment_window(display_solution)

    # Create an individual and test its fitness
    config.NUMBER_OF_CITIES = 5 
    world2 = World()
    ga2 = BaselineGA(world2)
    
    individual = [City(Pose(2,1), 'a'), City(Pose(3,0), 'b'), City(Pose(4,2), 'c'), City(Pose(5,6), 'd'), City(Pose(3,2), 'e')]   
    individual_fitness = ga2.calculate_fitness(individual)
    assert ga2.calculate_fitness(individual) == pytest.approx(13.66, 0.05)      
    
    print("Fitness test with 5 cities: " + str(individual_fitness))
    display_solution = Environment(world2, "Fitness Test")
    
    created_environment_window(display_solution)

    config.NUMBER_OF_CITIES = default_NUMBER_OF_CITIES

