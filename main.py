# Christian Meador - 011275575
from datetime import datetime

from router import Router


def get_valid_int(input_string) -> int:
       """
       Validates input is an integer and handles error checking.
       :param input_string: user input string to be validated.
       :return: valid integer
       """
       while True:
        if input_string.isdigit():
            return int(input_string)
        else:
            input_string = input("Please enter a valid integer: ")

def get_valid_time(input_string) -> datetime:
    """
    Validates that input is a valid time and returns the datetime object.
    :param input_string: user input string to be validated.
    :return: Valid datetime
    """

    while True:
        try:
            test = datetime.strptime(input_string, "%I:%M %p")
            date_time = datetime.combine(datetime.today(), test.time())
            return date_time
        except ValueError:
            input_string = input("Please enter a valid time eg. 5:00 PM: ")

# Press the green button in the gutter to run the script.
if __name__ == '__main__':

    # Instantiate Router class which handles truck loading, starting, tracking, and timing for the deliveries.
    #Also has helper methods for user interface usage.
    router = Router()

    # Loads data, loads trucks, and starts the delivery process for all trucks.
    router.start_deliveries()

    router.print_results_compact()

    # Beginning of WGUPS CLI
    finished = False
    while not finished:

        # Prompt user with initial UI Options.
        print("WGUPS User Interface:\n")
        print("1. Find status with ID and Time\n")
        print("2. Find status for all packages at Time\n")
        print("3. Find status for truck at Time\n")
        print("Enter q to quit.\n")

        # Takes user input
        key = input('Enter a key: ')

        # Exits program
        if key == 'q':
            finished = True
        # Option 1: Get status of a single package with ID and Time
        elif key == '1':
            user_input = input("Enter package ID: ")
            package_id = get_valid_int(user_input)

            # Ensures that the ID is within range of Package IDs
            if 1 <= package_id <= 40:
                user_input = input("Enter package time eg. 5:00 PM: ")
                valid_time = get_valid_time(user_input)

                # Displays package status at the entered time
                print(router.get_package_string(router.packages.lookup(package_id), valid_time))
            else:
                print("Invalid! Please enter an id between 1 and 40!\n")

        # Option 2: Get status of all packages at an entered time
        elif key == '2':
            user_input = input("Enter package time eg. 5:00 PM: ")
            valid_time = get_valid_time(user_input)
            router.print_all_packages_at_time(valid_time)

        # Option 3: Get status of a single truck at a given time
        elif key == '3':
            user_input = input("Enter truck number 1-3: ")
            truck_number = get_valid_int(user_input)

            # ensures that truck number is a valid option out of three trucks
            if 1 <= truck_number <= 3:
                user_input = input("Enter truck time eg. 5:00 PM: ")
                valid_time = get_valid_time(user_input)

                # Show truck status at the entered time
                router.print_truck_status(router.trucks[truck_number - 1], truck_number, valid_time)
            else: print("Invalid! Please enter a valid truck number 1-3!\n")
        else:
            print("Invalid Input!")

# (id, address, deadline, city, zip, weight):

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
