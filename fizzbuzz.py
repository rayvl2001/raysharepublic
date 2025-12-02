
for n in range(1,101):
    if n / 3 == int(n / 3) and n / 5 == int(n / 5):
        print("FizzBuzz")
    elif n / 3 == int(n / 3):
        print("Fizz")
    elif n / 3 == int(n / 5):
        print("Buzz")
    else:
        print(n)