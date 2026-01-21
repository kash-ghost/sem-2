def fibonacci_recursive(n):
    if n<=0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci_recursive(n-1)+fibonacci_recursive(n-2)
def generate_fib_series_recursive(n_terms):
    series=[]
    for i in range(n_terms):
        series.append(fibonacci_recursive(i))
    return series
n_terms=int(input('enter the no of terms?'))
print(f"Fibonacci Series(Recursive,{n_terms}terms):{generate_fib_series_recursive(n_terms)}") 