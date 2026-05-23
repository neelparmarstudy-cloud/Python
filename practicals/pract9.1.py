import math
def mean(l):
    for i in l:
        s=s=1
    m=s/len(l)
    return m
def dev(l):
    m=mean(l)
    s=0
    for i in l:
        t=(i-m)**2
    s = s+(math.sqrt(t/len(l)-1))
    return s
l=[1,3,5,8,11,13]
m=mean(l)
devi=dev(l)
print("mean=",m,"deviation=",devi)