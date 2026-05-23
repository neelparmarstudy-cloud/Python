d={'a':10,'b':20,'c':30,'d':40,'e':True}
d2={'f':1,'g':2,'h':3,'i':4,'j':False}
print(d)
print('elements in dictionary:')
for i in d:
    print(d[i])
print('after adding:')
d['f']='hello'
print(d)
print('after remove:')
d.pop('c')
print(d)
k=input("enter a key to search:")
print(k in d)
for i in d:
    print(i,d[i])
d.update(d2)
print(d)