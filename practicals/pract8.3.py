def fibbo(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        c=fibbo(n-1)+fibbo(n-2)
        return c
x=int(input('enter any number:'))
for i in range(0,x+1):
    ans=fibbo(i)
    print(ans,end=" ")