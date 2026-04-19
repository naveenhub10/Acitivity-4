def hammingWeight(n):
    count = 0
    
    while n:
        count += n & 1
        n >>= 1
    
    return count

# Example
print(hammingWeight(11))          # Output: 3
print(hammingWeight(128))         # Output: 1
print(hammingWeight(2147483645))  # Output: 30