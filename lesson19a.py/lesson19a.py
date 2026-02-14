# Function 1: Multiply using one operation (direct multiplication)
def multiply_one_iteration(n, m):
    return n * m


# Function 2: Multiply using N iterations (repeated addition)
def multiply_n_iterations(n, m):
    result = 0
    for _ in range(n):
        result += m
    return result


# Taking user input
N = int(input("Enter value for N: "))
M = int(input("Enter value for M: "))

# Calling functions
result1 = multiply_one_iteration(N, M)
result2 = multiply_n_iterations(N, M)

# Display results
print("Result using one iteration:", result1)
print("Result using N iterations:", result2)
