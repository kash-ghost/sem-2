number =int(input('enter a number'))
if number <= 1:
    is_prime_flag=False
else:
    is_prime_flag=True
    i=2
    while i*i<=number:
        if number%i==0:
            is_prime_flag=False
            break
        i += 1
if is_prime_flag:
    print(f"{number}is a prime number.")
else:
    print(f"{number}is not a prime number.")