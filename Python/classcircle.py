import math
class Circle:
    def __init__(self, radius):
        self.radius = radius
        if radius < 0:
            raise ValueError("Radius cannot be negative setting radius to 1")
        radius = 1
    def area(self):       
        return math.pi * self.radius ** 2
    def circumference(self):
        return 2 * math.pi * self.radius
    def diameter(self):
        return 2 * self.radius
    def __str__(self): 
        return f"Circle with radius: {self.radius} has diameter {self.diameter()} has area: {self.area()} and circumference: {self.circumference()}"
    
    
    class sphere:
        def __init__(self, radius):
            super().__init__(radius)
        def volume(self):  
            return (4/3) * math.pi * self.radius ** 3
        def surface_area(self):
            return 4 * math.pi * self.radius ** 2
        def __str__(self):
            return f"Sphere with radius: {self.radius} has volume: {self.volume()} and surface area: {self.surface_area()}" 
if __name__ == "__main__":
    c = Circle(5)
    s = Circle.sphere(5)
    print(c)