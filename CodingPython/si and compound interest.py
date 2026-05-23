print("simple Interest ")
p=int(input("enter Principal(p):"))
r=int(input("enter Rate(r):"))
t=int(input("enter Time(t):"))
si=(p*r*t)/100
print("\nSimple Interest is :",si)

print("compound Interest")
n=int(input("enter n for compound interest:"))
ci=p*(1+r/(100*n))**(n*t)
print("\ncompound Interest is :",ci)