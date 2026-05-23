D = {'Gujarat':'Gandhinagar','Maharashtra':'Mumbai','Tamilnadu':'Chennai','MP':'Bhopal','UP':'Lakhanav','HP':'Simala','JMK':'Srinagar','JMK':'Jammu','Rajasthan':'Jaipur','Ladakh':'Leh','Punjab':'Chandigad','Assam':'Disput'}

St = input("Enter State: ")

while(True):
    Cap = input("Enter Capital of: ")
    if D[St] == Cap:
        print("Your ans is correct.")
        break
    else:
        print("Your ans is incorrect,Enter Capital one more time: ")
