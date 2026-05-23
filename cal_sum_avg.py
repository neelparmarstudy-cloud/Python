#this program returns total sum & average of given numbers
s=0
n=int(input("enter any number:"))
for i in range(1,n+1):
    x=int(input("enter the number:"))
    s=s+x
avg=s/n
print("sum:",s,"\nAvg=",avg)