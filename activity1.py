# Same task: find sum of numbers from 1 to n

# O(n) approach
def sum_linear(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

# O(1) approach
def sum_constant(n):
    return n * (n + 1) // 2

n = 10
print("O(n) Sum:", sum_linear(n))
print("O(1) Sum:", sum_constant(n))
