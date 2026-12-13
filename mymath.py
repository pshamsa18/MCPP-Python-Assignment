def factorial(n):
    if n <0:
        return "Factorial is not defined for negative numbers"
    result=1
    for i in range (1,n+1):
        result=result*i
    return result

def is_prime(n):
    if n<=1:
        return False
    for i in range(2,n):
        if n % i==0:
          return False 
    return True

def reverse_number(n):
    if n<0:
        sign = -1
    else:
        sign = 1
    reverse_number=int(str(abs(n))[  : : -1])
    return sign* reverse_number

