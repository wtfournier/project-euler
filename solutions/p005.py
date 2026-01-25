"""
Project Euler Problem 5
Smallest Multiple
What is the smallest positive number that is evenly divisible by all of the numbers from 1 to 20
"""
def divisible(x):
    for i in range(3, 21):
        if x % i != 0:
            return False
    return True

if __name__ == "__main__":
    num = 2520
    while True:
        if divisible(num) == True:
            print(num)
            break
        num += 20