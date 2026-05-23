def new_list(l):
    l2=[]
    for i in l:
        if i not in l2:
            l2.append(i)
    return l2
l=[10,50,30,70,10,20,40,80,70,50]
l2=new_list(l)
print("old list:",l)
print("new list:",l2)