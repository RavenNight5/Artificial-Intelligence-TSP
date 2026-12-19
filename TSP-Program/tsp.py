# Main file

from world import World
from baselineGA  import *
from environment import Environment
from environment import *

from test_GA import *

import os
import time

error_message = ""
exeption_tail = " Please input again.\n"

clear_windows_automatically = False
clear_console_automatically = True

experiment_results = []  # Stores results (solution, fitness, time taken, instance number) for each GA run

open_windows = []

default_GA_count = 0
default_n_GA_count = 0

def main():
    """ Main method to run the TSP GA. Respond to the prompts in the terminal to control the execution.
    Select options to run the GA, modify its parameters, run tests, and clear open environment windows.
    """

    CLEAR_CONSOLE()
    clear_all_environments()

    def choose_GA():
        
        CLEAR_CONSOLE()

        global experiment_results
        experiment_results.clear()

        global clear_windows_automatically
        global clear_console_automatically
        global error_message

        print("--------------Run--------------")
        print(" [1]  Run GA")
        print(" [N]  Run GA n Ammount of Times\n")
        print("-------------Modify-------------")
        print(" [2]  Fitness Model = " + BaselineGA.return_fitness_model())
        print(" [3]  Search Model = " + BaselineGA.return_search_model())
        print(" [4]  Selection Model = " + BaselineGA.return_selection_model())
        print(" [5]  Crossover Model = " + BaselineGA.return_crossover_model())
        print(" [6]  Mutation Model = " + BaselineGA.return_mutation_model())
        print(" [7]  Stopping Criterion = " + BaselineGA.return_stopping_criteria())
        print(" [8]  config.py: ")
        print("         NUMBER_OF_CITIES = " + str(config.NUMBER_OF_CITIES) + 
              "\n         POPULATION_SIZE = "+ str(config.POPULATION_SIZE) + 
              "\n         CROSSOVER_RATE = "+ str(config.CROSSOVER_RATE) + 
              "\n         MUTATION_RATE = "+ str(config.MUTATION_RATE) + 
              "\n         MAX_MUTATIONS_PER_INDIVIDUAL = "+ str(config.MAX_MUTATIONS_PER_INDIVIDUAL) +
              "\n         MAX_NUMBER_OF_GENERATIONS = " + str(config.MAX_NUMBER_OF_GENERATIONS) + 
              "\n         MAX_GENERATION_TIME = "+ str(config.MAX_GENERATION_TIME))
        print("-------------Visual-------------")
        print(" [C]  Display Path Costs = " + str(Environment.return_show_path_costs()))
        print("-------------Tests-------------")
        print(" [T]  Run Tests")
        print("------------Settings------------")
        print(" [X]  Close All Open Environments")
        print(" [9]  Automatically Close Environments = " + str(clear_windows_automatically))
        print(" [0]  Automatically Clear Console = " + str(clear_console_automatically))
        print("\n(Note: environments may apear behind the terminal window)")

        print(error_message if error_message else "")

        option_input, valid, exceptionString = option_select(0, 9, ["t", "T", "c", "C", "x", "X", "n", "N"])  # Inclusive range

        if valid:
            error_message = ""

            CLEAR_CONSOLE()

            if option_input == "1":

                default_environment()

            elif option_input == "2":

                print("\nSelect Fitness Model:")
                print(" [1]  Euclidean Distance (Default)")
                print(" [2]  Manhattan Distance")
                print(" [3]  Cosine Distance")

                option_input, valid, exceptionString = option_select(1, 3)

                if valid:
                    if option_input == "1":
                        BaselineGA.update_fitness_model("Euclidean")
                    elif option_input == "2":
                        BaselineGA.update_fitness_model("Manhattan")
                    elif option_input == "3":
                        BaselineGA.update_fitness_model("Cosine")

                    choose_GA()

                else:
                    set_error_message("\n" + exceptionString + exeption_tail)

                    choose_GA()

            elif option_input == "3":

                print("\nSelect Search Model:")
                print(" [1]  None (Default)")
                print(" [2]  Simulated Annealing")

                option_input, valid, exceptionString = option_select(1, 2)

                if valid:
                    if option_input == "1":
                        BaselineGA.update_search_model("None")
                    elif option_input == "2":
                        BaselineGA.update_search_model("Simulated Annealing")

                    choose_GA()

                else:
                    set_error_message("\n" + exceptionString + exeption_tail)

                    choose_GA()

            elif option_input == "4":

                print("\nSelect Selection Model:")
                print(" [1]  Tournament (Default)")
                print(" [2]  Random")
                print(" [3]  Roulette Wheel")

                option_input, valid, exceptionString = option_select(1, 3)

                if valid:
                    if option_input == "1":
                        BaselineGA.update_selection_model("Tournament")
                    elif option_input == "2":
                        BaselineGA.update_selection_model("Random")
                    elif option_input == "3":
                        BaselineGA.update_selection_model("Roulette Wheel")

                    choose_GA()

                else:
                    set_error_message("\n" + exceptionString + exeption_tail)

                    choose_GA()
            
            elif option_input == "5":

                print("\nSelect Crossover Model:")
                print(" [1]  Order Crossover (Default)")
                print(" [2]  Two-Point Crossover")

                option_input, valid, exceptionString = option_select(1, 2)

                if valid:
                    if option_input == "1":
                        BaselineGA.update_crossover_model("Order")
                    elif option_input == "2":
                        BaselineGA.update_crossover_model("Two-Point")

                    choose_GA()

                else:
                    set_error_message("\n" + exceptionString + exeption_tail)

                    choose_GA()

            elif option_input == "6":

                print("\nSelect Mutation Model:")
                print(" [1]  Swap")
                print(" [2]  Flip")

                option_input, valid, exceptionString = option_select(1, 2)

                if valid:
                    if option_input == "1":
                        BaselineGA.update_mutation_model("Swap")
                    elif option_input == "2":
                        BaselineGA.update_mutation_model("Flip")

                    choose_GA()

                else:
                    set_error_message("\n" + exceptionString + exeption_tail)

                    choose_GA()

            elif option_input == "7":
                
                print("\nSelect Stopping Criteria:")
                print(" [1]  " + str(config.MAX_NUMBER_OF_GENERATIONS) + " Generations (see config.MAX_NUMBER_OF_GENERATIONS)")
                print(" [2]  Convergence")
                print(" [3]  Time (see config.MAX_GENERATION_TIME)")

                option_input, valid, exceptionString = option_select(1, 3)

                if valid:
                    if option_input == "1":
                        BaselineGA.update_stopping_criteria("Fixed Generations")
                    elif option_input == "2":
                        BaselineGA.update_stopping_criteria("Convergence")
                    elif option_input == "3":
                        BaselineGA.update_stopping_criteria("Time")

                    choose_GA()

                else:
                    set_error_message("\n" + exceptionString + exeption_tail)

                    choose_GA()

            elif option_input == "8":

                def choose_new_config_values():

                    global error_message

                    CLEAR_CONSOLE()
                
                    print("\nUpdate config.py (reset to default when program is run):")
                    print(" [1]  NUMBER_OF_CITIES = " + str(config.NUMBER_OF_CITIES) + 
                        "\n [2]  POPULATION_SIZE = "+ str(config.POPULATION_SIZE) + 
                        "\n [3]  CROSSOVER_RATE = "+ str(config.CROSSOVER_RATE) + 
                        "\n [4]  MUTATION_RATE = "+ str(config.MUTATION_RATE) + 
                        "\n [5]  MAX_MUTATIONS_PER_INDIVIDUAL = "+ str(config.MAX_MUTATIONS_PER_INDIVIDUAL) +
                        "\n [6]  MAX_NUMBER_OF_GENERATIONS = " + str(config.MAX_NUMBER_OF_GENERATIONS) + 
                        "\n [7]  MAX_GENERATION_TIME = "+ str(config.MAX_GENERATION_TIME))
                    print("-------------\n [R]  Return")
                    print(error_message if error_message else "")
                    
                    option_input, valid, exceptionString = option_select(1, 7, ["r", "R"])

                    if valid:
                        error_message = ""

                        CLEAR_CONSOLE()

                        if option_input == "1":
                            print("Input a value between 2 and 500.\n")

                            newval_input, valid, exceptionString = option_select(2, 500)
                            
                            if valid:
                                error_message = ""

                                # Bool to check if the MAX_MUTATIONS_PER_INDIVIDUAL is set to default or changed by user
                                default_max_mutations = (int(config.NUMBER_OF_CITIES * 2 / 3) == config.MAX_MUTATIONS_PER_INDIVIDUAL)
                                
                                config.NUMBER_OF_CITIES = int(newval_input)
                                
                                # Recalculate MAX_MUTATIONS_PER_INDIVIDUAL if the default is being used
                                if default_max_mutations:
                                    config.MAX_MUTATIONS_PER_INDIVIDUAL = int(config.NUMBER_OF_CITIES * 2 / 3)

                            else:
                                set_error_message("\n", "Value not accepted: must be between 2 and 500." + exeption_tail)

                                choose_new_config_values()

                        elif option_input == "2":
                            print("Input a value between 1 and 1000.\n")

                            newval_input, valid, exceptionString = option_select(1, 1000)
                            
                            if valid:
                                error_message = ""

                                config.POPULATION_SIZE = int(newval_input)
                            else:
                                set_error_message("\n", "Value not accepted: must be between 1 and 1000." + exeption_tail)

                                choose_new_config_values()

                        elif option_input == "3":
                            print("Input a value between 0.0 and 1.0.\n")

                            newval_input, valid, exceptionString = option_select(0.0, 1.0)
                            
                            if valid:
                                error_message = ""

                                config.CROSSOVER_RATE = float(newval_input)
                            else:
                                set_error_message("\nValue not accepted: must be between 0.0 and 1.0." + exeption_tail)

                                choose_new_config_values()

                        elif option_input == "4":
                            print("Input a value between 0.0 and 1.0.\n")

                            newval_input, valid, exceptionString = option_select(0.0, 1.0)
                            
                            if valid:
                                error_message = ""
                                
                                config.MUTATION_RATE = float(newval_input)
                            else:
                                set_error_message("\nValue not accepted: must be between 0.0 and 1.0." + exeption_tail)

                                choose_new_config_values()

                        elif option_input == "5":
                            print("\nInput a value between 1 and 100. Input 0 for the default calculation that scales with city count: NUMBER_OF_CITIES * 2 / 3.\n")

                            newval_input, valid, exceptionString = option_select(0, 100)
                            
                            if valid:
                                error_message = ""
                                
                                if int(newval_input) == 0:
                                    config.MAX_MUTATIONS_PER_INDIVIDUAL = int(config.NUMBER_OF_CITIES * 2 / 3)
                                else:
                                    config.MAX_MUTATIONS_PER_INDIVIDUAL = int(newval_input)
                            else:
                                set_error_message("\nValue not accepted: must be between 0 and 100." + exeption_tail)

                                choose_new_config_values()

                        elif option_input == "6":
                            print("Input a value between 1 and 1000.\n")

                            newval_input, valid, exceptionString = option_select(1, 1000)
                            
                            if valid:
                                error_message = ""
                                
                                config.MAX_NUMBER_OF_GENERATIONS = int(newval_input)
                            else:
                                set_error_message("\nValue not accepted: must be between 1 and 1000." + exeption_tail)

                                choose_new_config_values()

                        elif option_input == "7":
                            print("Input a value between 1 and 3600.\n")

                            newval_input, valid, exceptionString = option_select(1, 3600)
                            
                            if valid:
                                error_message = ""
                                
                                config.MAX_GENERATION_TIME = int(newval_input)
                            else:
                                set_error_message("\nValue not accepted: must be between 1 and 3600." + exeption_tail)

                        elif option_input.upper() == "R":
                            
                            return


                        choose_new_config_values()

                    else:
                        set_error_message("\n" + exceptionString + exeption_tail)

                        choose_new_config_values()
                
                choose_new_config_values()

            # Settings
            elif option_input == "9":
                clear_windows_automatically = not clear_windows_automatically

                main()

            elif option_input == "0":
                clear_console_automatically = not clear_console_automatically

                main()
            
            # Letter Inputs
            elif option_input.upper() == "T":

                test_environments()

            elif option_input.upper() == "X":
                
                clear_all_environments(True)

                main()

            elif option_input.upper() == "C":
                
                Environment.update_show_path_costs()

                main()

            elif option_input.upper() == "N":
                
                print("\nInput number of times to run GA:\n")

                option_input, valid, exceptionString = option_select(2, 100)

                if valid:
                    
                    default_environment(int(option_input))

                    choose_GA()

                else:
                    set_error_message("\n" + exceptionString + exeption_tail)

                    choose_GA()

        else:
            set_error_message("\n" + exceptionString + exeption_tail)

            choose_GA()

    choose_GA()

    input("\n------------------------------------\nPress any key to continue...\n------------------------------------\n\n\n\n")

    main()


def default_environment(runs=1):
    """ Creates a default environment, runs the GA and displays the solution. """
    global experiment_results

    global default_GA_count
    default_GA_count += 1

    global default_n_GA_count

    for run in range(runs):
        default_n_GA_count += 1

        print(f"\n--- Running GA Instance {default_GA_count} - Run {run + 1} of {runs} ---\n" if runs > 1 else f"\n--- Running GA Instance {default_GA_count} ---\n")

        world_name_n = "(INSTANCE " + str(default_GA_count) + " " + str(default_n_GA_count) + ")"
        solution_name_n = "(INSTANCE " + str(default_GA_count) + " " + str(default_n_GA_count) + ")"

        if runs == 1:
            world_name_n = "(INSTANCE " + str(default_GA_count) + ")"
            solution_name_n = "(INSTANCE " + str(default_GA_count) + ")"

        world = World()
        # Show cities in the random order they were created in
        display = Environment(world, "World " + world_name_n + "  |  Cities in a Random Order")

        created_environment_window(display)
        
        # Run the GA
        ga = BaselineGA(world) # <-- if you write multiple different GAs to compare, you can modify this line to test them out
        solution, fitness = ga.run_GA()
        
        # show cities in the order provided by the GA
        world.update_world(solution)

        print("Locations to visit = ", solution, sep="")

        experiment_results.append((solution, fitness, world.get_total_time_elapsed(), default_n_GA_count if runs > 1 else default_GA_count))
        
        display_solution = Environment(
            world, ("Best Individual " + 
            solution_name_n + "  |  " + 
            BaselineGA.return_fitness_model() + "  |  " +
            BaselineGA.return_search_model() + "  |  " +
            BaselineGA.return_selection_model() + "  |  " +
            BaselineGA.return_crossover_model() + "  |  " +
            BaselineGA.return_mutation_model() + "  |  " +
            BaselineGA.return_stopping_criteria()
        ))

        created_environment_window(display_solution)

    
    if experiment_results != []:
        print("\n---------------\n\nExperiment Results:\n-------------------")
        for result in experiment_results:
            print(f"Instance {result[3]}: Fitness = {result[1]}, Time Taken = {round(result[2], 2)} seconds")
    

    input("\n------------------------------------\nPress any key to continue...\n------------------------------------\n\n\n\n")

    return


def test_environments():
    """Instead of running the GA, run the tests defined in test_GA.py"""

    CLEAR_CONSOLE()

    def choose_test():
        
        global error_message

        print("Select which test to run:\n")
        print(" [1]  Fitness Test")
        print(" [2]  Selection Test")
        print(" [3]  Mutation Test")
        print(" [4]  Crossover Test")
        print("-------------------")
        print(" [5]  All Tests")
        print(error_message if error_message else "")

        option_input, valid, exceptionString = option_select(1, 5)

        CLEAR_CONSOLE()
        
        if valid:
            if option_input == "1":
                
                print("\n--------Fitness Test--------")
                test_fitness()
            elif option_input == "2":
                print("\n--------Selection Test--------")
                test_selection()
            elif option_input == "3":
                print("\n--------Mutation Test--------")
                test_mutation()
            elif option_input == "4":
                print("\n--------Crossover Test--------")
                test_crossover()
            elif option_input == "5":
                
                print("\n--------Fitness Test--------")
                test_fitness()
                print("----------------------------")
                print("\n--------Selection Test--------")
                test_selection()
                print("----------------------------")
                print("\n--------Mutation Test--------")
                test_mutation()
                print("----------------------------")
                print("\n--------Crossover Test--------")
                test_crossover()
                print("----------------------------")

        else:
            set_error_message("\n" + exceptionString + exeption_tail)

            choose_test()

    choose_test()

    return


""" Stores all environment windows and calls bring_environments_to_front to display them over the terminal. """
def created_environment_window(window):
    global open_windows

    open_windows.append(window)
    
    bring_environments_to_front()

    return


def clear_all_environments(direct=False):
    """ Closes all environment windows. """
    global open_windows
    global default_GA_count
    global default_n_GA_count

    if clear_windows_automatically:
        for window in open_windows:
            window.pane.close()
    
        default_GA_count = 0
        default_n_GA_count = 0
        open_windows.clear()

    if direct:
        for window in open_windows:
            window.pane.close()

        default_GA_count = 0
        default_n_GA_count = 0
        open_windows.clear()

    return


def bring_environments_to_front():
    """ Brings all the environment windows to the front. """
    global open_windows

    for window in open_windows:
        window.pane.lift()

    return


def option_select(optionScopeStart, optionScopeEnd, extraValidInputs=[]):
    """ Takes input from the player, checks if it's a number and in the specified range.
    If the input is valid then return with the input and no exception string.
    If the input is not valid the return with the input and an exception string.
    """
    option_input = input("")

    if optionScopeStart == 0.0 and optionScopeEnd == 1.0:  # Float input expected
        try:
            if (float(option_input) < optionScopeStart) or (float(option_input) > optionScopeEnd): # If the input by the player greater or less than than the range of options
                
                return option_input, False, "Input must be one of the options provided."
            
            else:  # Valid
                
                return option_input, True, ""
            
        except:
            
            return option_input, False, "Input must be one of the options provided."
        
    elif option_input.isnumeric():
        if (int(option_input) < optionScopeStart) or (int(option_input) > optionScopeEnd):
            
            return option_input, False, "Input must be one of the options provided."
        
        else:  # Valid

            return option_input, True, ""
    else:

        if option_input in extraValidInputs:  # If input is a specified valid character/string

            return option_input, True, ""
        
        else:

            return option_input, False, "Input must be one of the options provided in square brackets."


def set_error_message(*args):
    global error_message

    error_message = ""

    for arg in args:
        error_message += str(arg)

    return

def CLEAR_CONSOLE():
    if clear_console_automatically:
        os.system('cls' if os.name == 'nt' else 'clear')  # Run command 'clear' on Linux or 'cls' on Windows to clear the console

    return


if __name__ == "__main__":
    main()

    input("Press the Enter key to end program.")
    
