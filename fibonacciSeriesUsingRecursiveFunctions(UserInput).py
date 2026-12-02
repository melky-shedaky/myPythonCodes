###Fibonacci Series using Recursive Functions (User Input)
def fib(n):
    #if n<=1:
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)
n = int(input("Enter number : "))
print("Fibonacci Series:")
for i in range(n):
    print(fib(i), end=" ")
