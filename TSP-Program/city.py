import math

""" Contains the cities that the agent needs to visit. """
class City():
    
    def __init__(self, pose, name):
        """ pose: Pose object
            name: A single character (each city has a unique name)
        """
        self.pose = pose
        self.name = name        
    
    def set_text_object(self, text):
        """ Set the object used to display the city """
        self.text = text
    
    def get_text_object(self):
        """ Access the object used to display the city """    
        return self.text
    #---  
    
    def distance_to(self, city, world=None):
        """Calculates the distance between this city and the provided city """
        return math.dist([self.pose.x, self.pose.y], [city.pose.x, city.pose.y])
    
    # Added following distance calculations (see calculate_fitness in baselineGA.py)

    def manhattan_distance_to(self, city):
        """ Calculates the Manhattan distance between this city and the provided city """
        return abs(self.pose.x - city.pose.x) + abs(self.pose.y - city.pose.y)
    
    def cosine_distance_to(self, city):
        """ Calculates the Cosine distance between this city and the provided city """
        dot_product = self.pose.x * city.pose.x + self.pose.y * city.pose.y

        magnitude_self = math.sqrt(self.pose.x**2 + self.pose.y**2)
        magnitude_city = math.sqrt(city.pose.x**2 + city.pose.y**2)

        if magnitude_self == 0 or magnitude_city == 0:
            return 1.0  # Define cosine distance as 1 if either vector has zero magnitude
        
        cosine_similarity = dot_product / (magnitude_self * magnitude_city)

        return 1 - cosine_similarity  # Cosine distance is 1 - cosine similarity
    
    
    def __repr__(self):
        return f"<City name:{self.name}, pose:{self.pose}>"
            
    def __str__(self):
        return f"[{self.x},{self.y}]"
        
    def __eq__(self, other):
        if isinstance(other, City):
            return self.name == other.name
        return False

