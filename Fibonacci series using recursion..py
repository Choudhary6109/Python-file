def fibonacci(n):
    """
    Returns the n-th Fibonacci number using recursion.
    """
    # Base cases
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    # Recursive step
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# --- Test the Program ---
terms = 5
print(f"Fibonacci series up to {terms} terms:")
series = [fibonacci(i) for i in range(terms)]
print(series)

