import random
def game():
    ch=["Rock","paper","scissor"]
    user_ch=int(input("enter your choice 0:rock,1:paper,2:scissor:"))
    comp_ch=random.randint(0,2)
    print("Your choice:",ch[user_ch])
    print("computer choice:",ch[comp_ch])
    if user_ch==comp_ch:
        print("Draw")
    elif user_ch==0 and comp_ch==2:
        print("You won")
    elif user_ch==1 and comp_ch==0:
        print("You won")
    elif user_ch==2 and comp_ch==1:
        print("You won")
    else:
        print("you lost")
game()