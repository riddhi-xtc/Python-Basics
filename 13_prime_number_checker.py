print("================================")
print("       PRIME NUMBER CHECKER")
print("================================")

number = int(input("Enter a number: "))

is_prime = True

if number <= 1:
    is_prime = False

else:
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

if is_prime:
    print(number, "is a PRIME number.")

else:
    print(number, "is NOT a PRIME number.")

print("================================")