import math

""" Contains the cities that the agent needs to visit. """
class City():
    #distances = None

    """pose: Pose object
    name: a single character (each city has a unique name)
    """
    def __init__(self, pose, name):
         self.pose = pose
         self.name = name
         
    """Set the object used to display the city"""
    def set_text_object(self, text):
        self.text = text
    
    """Access the object used to display the city"""    
    def get_text_object(self):
        return self.text
    
    """Calculates the distance between this city and the provided city"""
    def distance_to(self, city, world): 
        # Euclidean distance
        return math.dist([self.pose.x, self.pose.y], [city.pose.x, city.pose.y]) 
    
    
    def __repr__(self):
        return f"<City name:{self.name}, pose:{self.pose}>"
            
    def __str__(self):
        return f"[{self.x},{self.y}]"
        
    def __eq__(self, other):
        return self.name == other.name

