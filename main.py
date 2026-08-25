def inp(string):
    while True:
        x = input(string)
        try:
            return int(x)
        except ValueError:
            print("Invalid input!")


def find_mid(low, high):
    return low + (high - low) // 2


def tell(mid):
    print(f"Your number is: {mid}")


def check():
    while True:
        try:
            choice = int(input("1. Low\n2. High\n3. Correct\n"))
            if choice in (1, 2, 3):
                return choice
            print("Invalid choice!")
        except ValueError:
            print("Invalid choice!")


low = inp("Enter Minimum Value: ")
high = inp("Enter Maximum Value: ")

if low > high:
    print("Minimum value cannot be greater than maximum value.")
    exit()

mid = find_mid(low, high)
tell(mid)

count = 0

while True:
    choice = check()

    if choice == 1:
        low = mid + 1

    elif choice == 2:
        high = mid - 1

    elif choice == 3:
        print("I'm reading your thoughts 🧠")
        break

    if low > high:
        print("Something went wrong. Please check your answers.")
        break

    mid = find_mid(low, high)
    tell(mid)
    count += 1

print(f"Number found in {count} attempts")
