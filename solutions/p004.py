"""
Project Euler Problem 4
Largest Palindrome Product

Find the largest palindrome made from the product of two 3-digit numbers.
"""
def product(x, y):
    max_pal = 0
    for num1 in range(x, 9, -1):
        for num2 in range(y, 99, -1):
            num3 = num1 * num2
            if str(num3) == str(num3)[::-1] and num3 > max_pal:
                max_pal = num3
    return max_pal


if __name__ == "__main__":
    print(product(999, 999))