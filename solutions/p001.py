"""
Project Euler Problem 1
Multiples of 3 or 5

Find the sum of all the multiples of 3 or 5 below 1000
"""

def solve(n): # find all multiples below n
    total = 0
    for num in range(1,n):
        if num % 3 == 0:
            total += num
        elif num % 5 == 0:
            total += num
        else:
            continue
    return total
    

if __name__ == "__main__":
    print(solve(1000))
