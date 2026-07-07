def get_int(prompt):

    while True:

        try:

            return int(input(prompt))
        
        except ValueError:

            print("Please enter a valid whole number.")

def get_float(prompt):

    while True:

        try:

            return float(input(prompt))
        
        except ValueError:

            print("Please enter a valid number.")

def get_non_empty(prompt):

    while True:

        value = input(prompt).strip()

        if value:

            return value
        
        print("This field cannot be blank.")