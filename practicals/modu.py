def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def multi(n1,n2):
    return n1*n2
def div(n1,n2):
    return n1/n2
def mode(n1,n2):
    return n1%n2
def sq(n1):
    return n1*n1
def fact(n1):
    if n1==1:
        return 1
    else:
        factorial=fact(n1-1)*n1
    return factorial