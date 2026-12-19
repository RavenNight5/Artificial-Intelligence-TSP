""" Most variables can be modufied during runtime using the terminal menu. """

# Dimensions in terms of the numbers of rows and columns
WORLD_WIDTH = 40  # 40
WORLD_HEIGHT = 20  # 20

# number of cites 
NUMBER_OF_CITIES = 8 # 8

# when performing path planning to calculate fitness,
# you may want to add some random walls to the environment by increasing this value:
NUMBER_OF_WALLS = 0

# GA parameters
POPULATION_SIZE = 30  # 30
CROSSOVER_RATE = 0.2
MUTATION_RATE = 0.05

MAX_NUMBER_OF_GENERATIONS = 10  # 20
MAX_GENERATION_TIME = 30  # Maximum time (in seconds) for GA to run when using "Time" stopping criteria
MAX_MUTATIONS_PER_INDIVIDUAL = int(NUMBER_OF_CITIES * 2 / 3) # Avoid too many mutations (can also be an integer)
