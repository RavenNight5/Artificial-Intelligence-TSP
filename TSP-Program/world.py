import random
import config
from pose import Pose
from city import City

""" Keeps track of the position of all the objects. """
class World():

    def __init__(self):
        self.max_x = config.WORLD_WIDTH - 1
        self.max_y = config.WORLD_HEIGHT - 1

        self.total_time_elapsed = 0.0  # Added to track total time GA spends planning
        self.occupied_locations = [] # So that two cities/walls don't get placed in the same location

        # Walls added to random locations
        self.walls = []  # List of Pose objects
        for i in range(config.NUMBER_OF_WALLS):
            self.walls.append(self.make_new_unoccupied_pose())
                 
        # Create cities in random locations      
        self.cities = []
        for i in range(config.NUMBER_OF_CITIES):            
            self.cities.append(City(self.make_new_unoccupied_pose(), chr(97+i)))


    def make_new_unoccupied_pose(self):
        """Returns a Pose within the environment that is not within occupied_locations and adds that location to occupied_locations"""
        newLoc = Pose(random.randint(0, self.max_x), random.randint(0, self.max_y))

        while newLoc in self.occupied_locations:
            newLoc = Pose(random.randint(0, self.max_x), random.randint(0, self.max_y))
        
        self.occupied_locations.append(newLoc)

        return newLoc

    
    def get_cities(self):
        """Access the list of cities"""
        return self.cities  
    
    def update_world(self, cities):
        """Set the Cities in a new order"""
        self.cities = cities
    
    def get_walls(self):
        """Access the list of walls"""
        return self.walls

    
    # Path planning
    
    def get_actions(self, pose):
        """Returns the locations that can be reached from the provided location (Pose object)"""
        possible_moves = []
        
        if self.is_xy_traversable(pose.x + 1, pose.y):
            possible_moves.append(Pose(pose.x + 1, pose.y))
             
        if self.is_xy_traversable(pose.x - 1, pose.y):
            possible_moves.append(Pose(pose.x - 1, pose.y))
        
        if self.is_xy_traversable(pose.x, pose.y + 1):
            possible_moves.append(Pose(pose.x, pose.y + 1))
        
        if self.is_xy_traversable(pose.x, pose.y - 1):
            possible_moves.append(Pose(pose.x, pose.y - 1))
            
        return possible_moves  

    def is_traversable(self, pose):
        """Checks if the agent can enter the x y pos provided"""
        return ( (pose not in self.walls) 
                   and (pose.x >= 0) and (pose.y >= 0) 
                    and (pose.x <= self.max_x) and (pose.y <= self.max_y) )
    
    def is_xy_traversable(self, x, y):
        return self.is_traversable(Pose(x, y))    
    
    def get_total_time_elapsed(self):
        """Return the total time (in seconds) the GA has been running in this world."""
        return getattr(self, 'total_time_elapsed', 0.0)

