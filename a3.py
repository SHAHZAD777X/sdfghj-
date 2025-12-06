def fact(n):
    if n == 0 or n==1:
        return 1
    else:
        return n*fact(n-1)
    

n=int(input("Enter a number:"))
if n<0:
    print("Factoril does not existvfor negative numbers")
else:
    print("The factorial of",n,"is",fact(n))