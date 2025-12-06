def fun1(bill,tip):
    t = round(bill * (1 + 0.01*tip))
    print("Pay amount:",t)

b=int(input("Enter bill amount:"))
t=int(input("Enter tip amount:"))
fun1(b,t)