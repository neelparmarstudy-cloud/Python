t=(39,'Neel','Parmar',72,True,11,13,False)
print('tuple items:')
for i in t:
    print(i,end=' ')
print("")
print('converted list from tuple:')
l=list(t)
print(l)
print('list after removing item:')
l.remove('Parmar')

t=tuple(l)