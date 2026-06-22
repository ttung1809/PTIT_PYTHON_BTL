def input_empty_string(message):
    while True:
        value = input(message)
        if value != "":
            return value
        print("Not empty!")


def input_valid_number(message):
    while True:
        try:
            number = int(input(message))
            if number < 0:
                print("The quantity of book is not negative!")
            return number
        except ValueError:
            print("Input not a valid value!")
            continue