a=input("Enter a number: ")

try:
    print(int(a)+10)
except:
    print("Invalid Input")
else:
    print("Else Block")
finally:
    print("Thankyou")
