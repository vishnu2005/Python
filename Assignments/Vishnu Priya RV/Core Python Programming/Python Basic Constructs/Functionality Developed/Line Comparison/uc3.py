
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
    
    def compare(self,other_line):
        l1=self.calculate_len()
        l2=other_line.calculate_len()
        if(l1==l2):
            print("Lines are same")
        elif(l1>l2):
            print("Line-1 is greater than Line-2")
        else:
            print("Line-2 is greater than Line-1")


l1 = Line(2, 5, 3, 8)
l2 = Line(2, 5, 3, 8)
l3 = Line(3, 8, 2, 5)  
l4 = Line(0, 0, 10, 10)

print("Length of l1:", l1.calculate_len())

l1.compare(l2)
l3.compare(l4)
