
import math

print("Welcome to Line Comparison Computation Program")

class Line:
    def __init__(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def calculate_len(self):
        return math.sqrt((self.x2 - self.x1)**2 + (self.y2 - self.y1)**2)

    def is_equal(self, other_line):
        return (
            (self.x1 == other_line.x1 and self.y1 == other_line.y1 and
             self.x2 == other_line.x2 and self.y2 == other_line.y2)
            or
            (self.x1 == other_line.x2 and self.y1 == other_line.y2 and
             self.x2 == other_line.x1 and self.y2 == other_line.y1)
        )


l1 = Line(2, 5, 3, 8)
l2 = Line(2, 5, 3, 8)
l3 = Line(3, 8, 2, 5)  
l4 = Line(0, 0, 10, 10)

print("Length of l1:", l1.calculate_len())

print("l1 == l2:", l1.is_equal(l2))  
print("l1 == l3:", l1.is_equal(l3))  
print("l1 == l4:", l1.is_equal(l4))  
