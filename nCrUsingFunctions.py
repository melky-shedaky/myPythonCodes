###NCR Calculation
##nCr =      n!
##     ____________
##        r!(n-r)!

#in program nCr Calculation
def Factiorial(n):
    f=1
    for i in range(1,n+1):
        f *= i
    return f

def nCr(n,r):
    return Factiorial(n)//(Factiorial(r)*Factiorial(n-r))

print("ncr : ",nCr(5,3))

##User Input
def fact(n):
    f = 1
    for i in range(1, n + 1):
        f *= i
    return f

def ncr(n, r):
    return fact(n) // (fact(r) * fact(n-r))

n = int(input("Enter n: "))
r = int(input("Enter r: "))
print("nCr =", ncr(n, r))
