#Factiorial using Recursive Functions
def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        f=n*fact(n-1)
    return f
##user choice
n=int(input("Enter a number : "))
print("Factiorial is",fact(n))
##in code value
#print("Factiorial is",fact(5))
