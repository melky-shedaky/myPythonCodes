# Sum of digits of a number using Recursion
def sumN(n):
    if n == 0:
        return 0
    else:
        s = (n % 10) + sumN(n // 10)
        return s
n=int(input("enter a number: "))
print(sumN(n))
