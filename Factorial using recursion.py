def factorial(n):
    """
    Calculates the factorial of a number using recursion.
    """
    # Base Case: 0! and 1! are both 1
    if n == 0 or n == 1:
        return 1

    # Recursive Case: n! = n * (n-1)!
    else:
        return n * factorial(n - 1)


# --- Test the Program ---
if __name__ == "__main__":
    try:
        num = int(input("Enter a non-negative integer: "))

        if num < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            result = factorial(num)
            print(f"The factorial of {num} is {result}")

    except ValueError:
        print("Invalid input! Please enter an integer.")