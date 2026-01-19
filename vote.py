try:
    age = int(input("Enter your name:"))
   if age>=18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")
except ValueError:
    print("Please Enter valid integer:")
