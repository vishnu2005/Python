class Temperature:
    def __init__(self):
        pass
    def to_farenheit(self,temp_c):
        temp_f=temp_c*(9/5)+32
        return f"Farenheit:{temp_f} F"
    def to_celsius(self,temp_f):
        temp_c=(temp_f-32)/(9/5)
        return f"Celsius:{temp_c} C"

t=Temperature()
print(t.to_farenheit(0))
print(t.to_celsius(230))
