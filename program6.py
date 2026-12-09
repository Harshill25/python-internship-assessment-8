num = int(input("Enter a number: "))
start = int(input("Enter range starting number: "))
end = int(input("Enter range ending number: "))

if start <= num <= end:
    print("Number is within the range.")
else:
    print("Number is outside the range.")