def factorial (n):
    """Calculate the factorial of a non-negative integer n."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
    
fact_number = factorial(int(input("Enter a non-negative integer to calculate its factorial: ")))
print(f"The factorial is: {fact_number}")