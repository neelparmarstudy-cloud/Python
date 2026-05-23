import matplotlib.pyplot as pt
import random
def relu(x):
    y=max(0,x)
    return y

x=[]
y=[]
for i in range(10):
    l=random.randint(-5,5)
    x.append(l)
    y.append(relu(l))
print(x)
print(y)
pt.scatter(x,y)
pt.show()