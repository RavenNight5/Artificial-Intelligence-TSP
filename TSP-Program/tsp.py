# Main file

from world import World
from baselineGA  import *
from environment import Environment

import time

def main():
    world = World()

    # Show cities in the random order they were created in
    display = Environment(world, "world -- cities in random order")  
    
    # Run the GA
    ga = BaselineGA(world)
    solution, fitness = ga.run_GA()
    
    # Show cities in the order provided by the GA
    world.update_world(solution)
    print("Locations to visit: ", solution, " Fitness:", fitness)
    display_solution = Environment(world, "Best individual")


if __name__ == "__main__":
    main()
    input("Press the Enter key to end program.")

