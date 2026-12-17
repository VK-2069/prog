#x = int(input("What is x? "))
#y = int(input("What is y? "))
#if x == y:
#    print("x is equal to y")
#else:
#    print("x is not equal")

def main():
    x = int(input("What is x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

main()

