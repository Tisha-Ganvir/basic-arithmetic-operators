a=float(input("enter first number:"))
b=float(input("enter second number:"))

print("choose an operation:")
print("+ for addition")
print("- for subtraction")
print("* for multiplication")
print("/ for division")

i=input("enter operation")

if i=="+":
    r=a+b
    print(f"Result: {a}+{b} =",r)

if i=="-":
    r=a-b
    print(f"Result: {a}-{b} =",r)

if i=="*":
    r=a*b
    print(f"Result: {a}*{b}", r)

if i=="/":
    if b==0:
        print("division by 0 is not possible")

    else:
        r=a/b
        print(f"Result: {a}/{b}", r)
