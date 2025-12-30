def factorial(n):
    """Calculate the factorial of a non-negative integer n."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

factorial_of_ = 5
factorial(factorial_of_)
print(f"The factorial of {factorial_of_} is: {factorial(factorial_of_)}")