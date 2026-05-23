day={'monday':39,'tuesday':44,'wednesday':50,'thursday':30,'friday':43,'saturday':39,'sunday':49}
print("days having  temperature between 40 and 50")
for i in day:
    if day[i] >= 40 and day[i] <= 50:
        print(i)