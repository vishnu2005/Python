import math
print("Welcome to Line Comparison Computation Program")
      
class Line:
    def __init__(self,x1,y1,x2,y2):
        self.x1=x1
        self.y1=y1
        self.x2=x2
        self.y2=y2

    def calculate_len(self):
        len=math.sqrt((self.x2-self.x1)**2 + (self.y2-self.y1)**2)
        return len
    
l=Line(2,5,3,8)
print("Length of line:",l.calculate_len())

        
        