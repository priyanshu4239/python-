n = int(input("enter the number"))

if n<0:
    print("factoria; not exixt for negative number")
elif n==0 or n==1:
    print("the factorial is 1")
else:
    factorial = 1
    for i in range(1,n+1):
        factorial *=i
    print(f"The factorial of {n} is {factorial}")    


