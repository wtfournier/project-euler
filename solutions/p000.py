"""
Project Euler Problem 0
Problem Zero

Among the first 459000 square numbers, what is the sum of all the odd squares?
"""

def solve(n):
    total = 0
    for num in range(1, n+1, 2): #only odd numbers
        total += (num ** 2)
    return total


if __name__ == "__main__":
    print(solve(459000))

