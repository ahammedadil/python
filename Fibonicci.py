def fib(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n - 1) + fib(n - 2)

n = int(input("Enter the number of Fibonacci Series to generate: "))

# Generate Fibonacci sequence
f = [fib(i) for i in range(n)]

print(f"The first {n} numbers in the Fibonacci sequence are: {f}")

check = int(input("Enter the number to be searched: "))

if check in f:
    print(f"The number {check} is a Fibonacci Number.")
else:
    print(f"The entered number {check} is not a Fibonacci Number.")
