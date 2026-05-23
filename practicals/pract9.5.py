import matplotlib.pyplot as pt 
import random
l=[]
for i in range(100):
    x=random.randrange(0,11)
    l.append(x)
print(l)
pt.xlabel("Spi")
pt.ylabel("Students")
pt.hist(l)
pt.show()