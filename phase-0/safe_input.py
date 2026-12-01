while True:
    answer = input("Enter a number (or q to quit): ")

    if answer.lower() == "q":
        print("Bye!")
        break

    try:
        number = float(answer)
        print(f"{number} squared is {number ** 2}")
    except ValueError:
            print(f"'{answer}' isn't a number. Try again.")