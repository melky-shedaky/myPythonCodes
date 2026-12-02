##wap to perform the following using functions
##factorial
##ncr
##sum of list elements
##square of list elements
##*** Use As many Function you can
##using Menu Choice
##
##output :::
##    1. fact
##    2. ncr
##    3. sum of list
##    4. sq of l
##    5. exit
##    enter choice : 
def fact(n):
    f = 1
    for i in range(1, n + 1):
        f = f * i
    return f


def ncr():
    n = int(input("Enter n: "))
    r = int(input("Enter r: "))

    a = fact(n)
    b = fact(r)
    c = fact(n - r)

    result = a // (b * c)
    print("NCR =", result)


def sumlist():
    l = list(map(int, input("Enter list: ").split()))
    s = 0

    for i in l:
        s = s + i

    print("Sum =", s)


def squarelist():
    l = list(map(int, input("Enter list: ").split()))

    for i in l:
        print(i * i, end=" ")


def menu():
    print("\n1. fact")
    print("2. ncr")
    print("3. sum of list")
    print("4. sq of l")
    print("5. exit")


while True:
    menu()
    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number: "))
        print("Factorial =", fact(n))

    elif ch == 2:
        ncr()

    elif ch == 3:
        sumlist()

    elif ch == 4:
        squarelist()

    elif ch == 5:
        print("Exit")
        break

    else:
        print("Invalid choice")
