#This program prints Younger or greater based on the udf inputs

ram=int(input("enter ram age:"))
shyam=int(input("enter shyam age:"))
khan=int(input("enter khan age:"))

if(ram > shyam and ram > khan):
    print('ram is eldest')
elif(shyam > ram and shyam > khan):
    print('shyam is eldest')
elif(khan > ram and khan > shyam):
    print('khan is eldest')
else:
    print('All have same age.')
    
if(ram < shyam and ram < khan):
    print("ram is youngest")
elif(shyam < ram and shyam < khan):
    print("shyam is youngest")
elif(khan < ram and ram < shyam):
    print("khan is youngest")