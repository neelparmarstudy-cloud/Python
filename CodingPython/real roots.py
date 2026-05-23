#Finding real roots 
import math
a=int(input("Enter coefficient of a:"))
b=int(input("Enter coefficient of b:"))
c=int(input("Enter coefficient of c:"))

d=(b**2)-4*a*c
if(d<0):
    print("there are no real roots for this coefficient")
else:
    r1=(-b + math.sqrt(d))/(2*a)
    r2=(-b - math.sqrt(d))/(2*a)
    print("root 1=",r1)
    print("root 2=",r2)