def employee(name):
    print(name)

def salary(exp):
    if exp>=5:
        return 3000000
    elif exp>=3:
        return 1000000
    else:
        return 5000000
    
n=input("Enter the name of the employee:")
employee(n)
exp=int(input("Enter the experience of the employee:"))
a = salary(exp)
print("The salary of the employee is",a)