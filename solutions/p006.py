"""
Project Euler Problem 6
Sum Square Difference

Find the difference between the sum of the squares of the first one hundred natural numbers and the square of the sum.
"""

def solve(n): #number of squares
    numbers = list(range(1, n+1))
    square_of_the_sum = sum(numbers) ** 2
    sum_of_the_squares = 0
    
    for number in numbers:
        square = number ** 2
        sum_of_the_squares += square
    
    sum_square_difference = square_of_the_sum - sum_of_the_squares
    return sum_square_difference
if __name__ == "__main__":
    print(solve(100))
