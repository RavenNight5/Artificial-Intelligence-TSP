from graphics import *

include_line_costs = True

""" Code for displaying the world. """
class Environment():

    def __init__(self, world, window_name = "World"):
        # Make a copy of the world an attribute, so that the graphics have access
        self.world = world

        # How many pixels the grid if offset in the window
        self.offset = 10
        
        # How many pixels correspond to each coordinate.
        self.magnify = 30

        # How big to make "characters" when not using images
        self.cSize = 0.4

        # How big to make objects when not using images
        self.oSize = 0.6

        # Setup window and draw objects
        self.pane = GraphWin(window_name, ((2*self.offset)+((self.world.max_x+1)*self.magnify)), ((2*self.offset)+((self.world.max_y+1)*self.magnify)))
        self.pane.setBackground("white")
        self.drawBoundary()
        self.drawGrid()
        
        self.drawWalls()
        
        self.pathLines = []
        self.pathLabels = []
        self.drawCities()


    # World - boundary, grid and walls

    def drawBoundary(self):
        """Draw the World boundary as a rectangle"""
        rect = Rectangle(self.convert(0, 0), self.convert(self.world.max_x+1, self.world.max_y+1))
        rect.draw(self.pane)

    def drawGrid(self):
        """Draw gridlines to visualise the coordinates"""
        lineColor = "gray77"

        # Vertical lines
        vLines = []
        for i in range(self.world.max_x+1):
            vLines.append(Line(self.convert(i, 0), self.convert(i, self.world.max_y+1)))
            vLines[i].setOutline(lineColor)
        for line in vLines:
            line.draw(self.pane)

        # Horizontal lines
        hLines = []
        for i in range(self.world.max_y + 1):
            hLines.append(Line(self.convert(0, i), self.convert(self.world.max_x+1, i)))
            hLines[i].setOutline(lineColor)
        for line in hLines:
            line.draw(self.pane)
               
    def drawWalls(self):
        """Draw walls as black rectangles"""
        for wall in self.world.get_walls():
            w = Rectangle(self.convert(wall.x, wall.y), self.convert(wall.x + 1, wall.y + 1)) 
            w.setFill("black")
            w.draw(self.pane)


    # Cities - text objects

    def drawCities(self):
        """Uses a Text object to display the locations of the cities. Draws lines between the cities to show the path taken to visit them"""
        
        self.pathLines = []
        self.pathLabels = []  # Added to store distance labels between cities
        counter = 0

        for city in self.world.get_cities():
            city.set_text_object( Text(self.convert2(city.pose.x, city.pose.y), str(city.name) + str(counter)) )
            city.get_text_object().setSize(18)
            city.get_text_object().draw(self.pane)
            
            # draw lines between the cities
            if (counter < len(self.world.get_cities())):
                if (counter < len(self.world.get_cities())-1):  # If the agent has not yet reached the last city in the list
                    city2 = self.world.cities[counter+1]  # The city the agent is travelling to is the next one in the list
                else:
                    city2 = self.world.cities[0]  # When the agent has reached the last city in the list, the agent returns to the first city
                
            
                p1 = self.convertPathPoint(city.pose.x, city.pose.y)
                p2 = self.convertPathPoint(city2.pose.x, city2.pose.y)
                line = Line(p1, p2)
                self.pathLines.append(line)
                line.draw(self.pane)

                # Calculate the cost of each path
                
                if include_line_costs == True:
                    try:
                        dist = city.distance_to(city2)
                    except Exception:
                        # fallback Euclidean
                        dx = city.pose.x - city2.pose.x
                        dy = city.pose.y - city2.pose.y
                        dist = (dx*dx + dy*dy) ** 0.5

                    mid_x = (p1.x + p2.x) / 2.0
                    mid_y = (p1.y + p2.y) / 2.0
                    label = Text(Point(mid_x, mid_y), f"{dist:.1f}")
                    label.setSize(12)
                    label.draw(self.pane)
                    self.pathLabels.append(label)
            
            counter = counter + 1

    def update(self):
        """Removes the cities and lines between them, and re-draws them"""
        for city in self.world.get_cities(): 
            city.get_text_object().undraw()
        for pathLine in self.pathLines: 
            pathLine.undraw()
        for label in getattr(self, 'pathLabels', []):
            label.undraw()
        self.drawCities()

    def update_show_path_costs():
        global include_line_costs

        include_line_costs = not include_line_costs

    def return_show_path_costs():
        global include_line_costs
        
        return include_line_costs

    
    # Pose convertion methods
    
    def convert(self, x, y):
        """Take x and y coordinates and transform them for using offset and magnify.   
        This conversion works for the grid lines. 
        """
        newX = self.offset + (x * self.magnify)
        newY = self.offset + (y * self.magnify)
        return Point(newX, newY)

    def convert2(self, x ,y):
        """Take x and y coordinates and transform them for using offset and magnify.    
        This conversion works for objects, returning the centre of the relevant grid square.
        """
        newX = (self.offset + 0.5*self.magnify) + (x * self.magnify)
        newY = (self.offset + 0.5*self.magnify) + (y * self.magnify)
        return Point(newX, newY)
        
    def convertPathPoint(self, x, y):
        """Take x and y coordinates and transform them for using offset and magnify.
        This conversion works for the path lines, returning just above the centre of the relevant grid square.
        """
        newX = self.offset + ((x+0.5) * self.magnify)
        newY = self.offset + ((y+0.1) * self.magnify)
        return Point(newX, newY)


