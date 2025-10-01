# Python program to implement
# dice throw problem using recursion

def noOfWays(m, n, x):
    
    # Base case: Valid combination
    if n == 0 and x == 0:
        return 1
    
    # Base case: Invalid combination
    if n == 0 or x <= 0:
        return 0
    
    ans = 0
    
    # Check for all values of m.
    for i in range(1, m + 1):
        ans += noOfWays(m, n - 1, x - i)
    
    return ans

if __name__ == "__main__":
    m = 6
    n = 3
    x = 8
    print(noOfWays(m, n, x))
