a = 5
b = 0

try:
    print(a / b)
except ZeroDivisionError as e:
    print("You cannot divide a number by zero:", e)
except ValueError as e:
    print("You entered an invalid number:", e)
finally:
    print("Execution completed")
    try:
        a = int(input("Enter a number: "))
        print("You entered:", a)
    except ValueError as e:
        print("You entered an invalid number:", e)
