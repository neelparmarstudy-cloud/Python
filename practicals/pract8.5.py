def gcd(a,b):
    if b==0:
        return a
    else:
        ans=gcd(b,a % b)
        return ans
a=44
b=56
print("gcd of",a,"&",b,"is",gcd(a,b))