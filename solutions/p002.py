"""
Project Euler Problem 2
Even Fibonacci Numbers

By considering the terms in the Fibonacci sequence whose values do not exceed four million, find the sum of the even-valued terms.
"""

def solve(n): # n = maximum value of terms
    fib1 = 1
    fib2 = 2
    even_total = 0

    while True:
        if fib2 % 2 == 0:
            even_total += fib2
        fib_new = fib1 + fib2
        if fib_new > n:
            return even_total
        fib1 = fib2
        fib2 = fib_new



if __name__ == "__main__":
    print(solve(4000000))
