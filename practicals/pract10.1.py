def palin(s):
    rs=s[::-1]
    if s==rs:
        print("is palindrome.")
    else:
        print("not palindrome.")
s=input("enter any string:")
palin(s)