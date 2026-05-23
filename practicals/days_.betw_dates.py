#A python code which calculates and prints the no. of days between two given dates.
import datetime
def dbd(D1,D2):
    format = "%Y-%m-%d"  
    d1 = datetime.datetime.strptime(D1,format)
    d2 = datetime.datetime.strptime(D2,format)
    return abs((d2 - d1).days)
    
D1 = "2023-01-01"
D2 = "2024-01-01"
Days = dbd(D1,D2)
print(f"The number of days between \t {D1} \t and \t {D2} \t is  \t {Days} days.")