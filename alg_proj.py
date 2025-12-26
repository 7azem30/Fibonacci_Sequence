def fib(n: int):
    
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    return fib(n-2) + fib(n-1)

n = 6
print(fib(n))



def fib2(n: int):
    prev = 0
    cur = 1

    for i in range(2, n+1):
        prev, cur = cur, prev+cur
    
    return cur

n = 6
print(fib2(n))


