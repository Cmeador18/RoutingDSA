from datetime import datetime

from hashtable import HashTable
from package import Package
from reader import Reader
from truck import Truck


class Router:
    """
    Class Router that handles much of the higher level delivery logic for WGUPS.
    It loads data, initializes trucks, starts deliveries and handles status queries.
    """

    def get_package_string(self, temp_package: Package, time_to_check) -> str:
        """
        Returns the string representation of the package's status at a given time.
        Handles special case of package #9 address correction.
        :param temp_package: the package object to be represented
        :param time_to_check: the datetime object to determine status
        :return: formatted string representation of the package and its status
        """

        # Time when other delayed packages
        update_time = datetime.strptime("9:05 AM", "%I:%M %p").time()
        update_date_time = datetime.combine(time_to_check.date(), update_time)

        # Time when package 9 correction comes in
        update_time_9 = datetime.strptime("10:20 AM", "%I:%M %p").time()
        update_date_time_9 = datetime.combine(time_to_check.date(), update_time_9)

        # Figures out status of package based on time
        if time_to_check < temp_package.departure_time:
            temp_status = "at the hub"
            temp_departure = "TBD"
            temp_address = temp_package.address
            temp_zip = temp_package.zip
        elif time_to_check < temp_package.time_delivered:
            temp_status = "en route"
            temp_departure = temp_package.departure_time.time()
            temp_address = temp_package.address
            temp_zip = temp_package.zip
        else:
            temp_status = f"delivered at {temp_package.time_delivered.time()}"
            temp_departure = temp_package.departure_time.time()
            temp_address = temp_package.address
            temp_zip = temp_package.zip

        delayed_packages_id = [6, 25, 28, 32]

        if time_to_check < update_date_time and temp_package.id in delayed_packages_id:
            temp_status = "delayed"

            # Take care of package 9 update for UI
        if (time_to_check < update_date_time_9) and temp_package.id == 9:
            temp_status = "delayed"
            temp_address = "300 State St"
            temp_zip = "84103"

        return (f"ID: {temp_package.id} | "
                f"Status: {temp_status} | "
                f"Departure: {temp_departure} | "
                f"Deadline: {temp_package.deadline.time()} | "
                f"Address: {temp_address} | "
                f"City: {temp_package.city} | "
                f"Zip: {temp_zip} | "
                f"Weight: {temp_package.weight} | "
                f"Note: {temp_package.special_note}\n")

    def __init__(self):
        """
        Initializes the Router class with empty data for addresses, packages, trucks, today's date and total mileage.
        """

        self.addresses = []
        self.distance_table = []
        self.address_table = []
        self.packages = None
        self.trucks = []
        self.total_miles = 0
        self.today = datetime.today()

    def load_data(self) -> None:
        """
        Loads data from the files using class Reader.
        Also initializes the address hash table for constant time address to int lookup for distance matrix.
        """

        rdr = Reader()
        rdr.get_packages("package_file.csv")
        rdr.get_distance_table_and_addresses("distance_table.csv")

        # GET DISTANCE MATRIX
        self.distance_table = rdr.distance_table
        # GET ADDRESSES
        self.addresses = rdr.addresses
        # GET PACKAGES
        self.packages = rdr.packages

        # CREATE ADDRESS LOOKUP TABLE
        self.address_table = HashTable(40)
        for i, address in enumerate(self.addresses):
            self.address_table.insert(address, i)

    def load_trucks(self) -> None:
        """
        Loads all three trucks with packages and sets their starting time.
        """

        # Load truck 1
        truck1_packages_id = [1,2,34,31,7,19,13,11,12,24,14,35,16,15,30,20]
        truck1_packages = [self.packages.lookup(package_id) for package_id in truck1_packages_id]

        # Load truck 2
        truck2_packages_id = [3, 18, 6, 10, 29, 33, 4, 25, 37, 38, 17, 40, 36]
        truck2_packages = [self.packages.lookup(package_id) for package_id in truck2_packages_id]

        # Load truck 3
        truck3_packages_id = [23, 9, 39, 26, 27, 28, 5, 32, 21, 22, 8]
        truck3_packages = [self.packages.lookup(package_id) for package_id in truck3_packages_id]

        # Truck 1 start time
        start_time = datetime.strptime("8:00 AM", "%I:%M %p").time()
        start_date_time = datetime.combine(self.today, start_time)  # combines today's date with the time

        # Truck 2 start time
        start_time2 = datetime.strptime("9:05 AM", "%I:%M %p").time()
        start_date_time2 = datetime.combine(self.today, start_time2)

        # Truck 3 start time
        start_time3 = datetime.strptime("11:20 AM", "%I:%M %p").time()
        start_date_time3 = datetime.combine(self.today, start_time3)

        # Instantiate truck objects
        truck = Truck(truck1_packages, start_date_time)
        truck2 = Truck(truck2_packages, start_date_time2)
        truck3 = Truck(truck3_packages, start_date_time3)

        self.trucks.extend([truck, truck2, truck3])

    def start_deliveries(self) -> None:
        """
        Loads data and trucks, starts deliveries for all trucks, then adds mileage for all trucks.
        """

        self.load_data()
        self.load_trucks()
        for truck in self.trucks:
            truck.deliver_packages(self.packages, self.distance_table, self.address_table)

        self.total_miles = self.trucks[0].mileage + self.trucks[1].mileage + self.trucks[2].mileage

    def print_results_compact(self) -> None:
        """
        Prints results in compact format for all 40 packages post-delivery.
        """
        for i in range(1,41):
            temp_package = self.packages.lookup(i)
            print((f"ID: {temp_package.id} | "
                f"Status: {temp_package.status} | "
                f"Departure: {temp_package.departure_time.time()} | "
                f"Deadline: {temp_package.deadline.time()} | "
                f"Address: {temp_package.address} | "
                f"City: {temp_package.city} | "
                f"Zip: {temp_package.zip} | "
                f"Weight: {temp_package.weight} | "
                f"Note: {temp_package.special_note}"))
        print(f"\nTruck 1 Mileage: {self.trucks[0].mileage}")
        print(f"Truck 2 Mileage: {self.trucks[1].mileage}")
        print(f"Truck 3 Mileage: {self.trucks[2].mileage}")
        print(f"\nTotal Miles: {self.total_miles}\n")

    def print_results(self) -> None:
        """
        Prints detailed delivery results for all 40 packages post-delivery.
        """

        for i in range(1, 41):
            temp_package = self.packages.lookup(i)

            print(f'ID: {temp_package.id} \n'
                  f'Address: {temp_package.address} \n'
                  f'Deadline: {temp_package.deadline.time()} \n'
                  f'City: {temp_package.city} \n'
                  f'Zip: {temp_package.zip} \n'
                  f'Weight: {temp_package.weight} \n'
                  f'Time Delivered: {temp_package.time_delivered.time()} \n'
                  f'Departure Time: {temp_package.departure_time.time()} \n'
                  f'Special Note: {temp_package.special_note} \n'
                  f'Status: {temp_package.status} \n')

    def print_all_packages_at_time(self, time_to_check) -> None:
        """
        Prints status of every package at an entered time.
        :param time_to_check: datetime object to compare against and display correct status
        """

        temp_string = ""
        for i in range(1, 41):
            temp_package = self.packages.lookup(i)
            temp_string += self.get_package_string(temp_package, time_to_check)

        print(temp_string)

    def print_truck_status(self, truck, truck_number, time_to_check) -> None:
        """
        Prints status for a specific truck at a given time.
        Displays total distance traveled and amount of packages delivered and total.
        :param truck: truck object
        :param truck_number: index to label truck (1-3)
        :param time_to_check: datetime object to check for truck status
        """

        amount_delivered = 0
        addresses_travelled = set()
        packages_string = ""

        # Loops through every package on the truck and gets delivery information ready
        for temp_package in truck.packages:
            if temp_package.time_delivered <= time_to_check:
                amount_delivered += 1
                addresses_travelled.add(temp_package.address)
            packages_string += self.get_package_string(temp_package, time_to_check)

        # If the truck is done then finally add the hub as the final address traveled
        if amount_delivered == len(truck.packages):
            addresses_travelled.add(truck.hub)

        # Calculate how far the truck has traveled so far based on addresses visited and recorded distance per
        # location from truck. This assumes distance_to_locations is recorded in order, which it is by design.
        amount_travelled = 0
        for i, address in enumerate(addresses_travelled):
            amount_travelled += truck.distance_to_locations[i]

        print(f'Truck {truck_number} Status: \n')
        print(f'Time Checked: {time_to_check.time()} \n')
        print(f'Distance Travelled: {amount_travelled} \n')
        print(f'Amount Delivered: {amount_delivered} \n')
        print(f'Total Amount: {len(truck.packages)} \n')

        print(f'All packages:\n{packages_string} \n')

    # def print_all_trucks_status(self):
    #     for trucks in self.trucks:
    #         for package in trucks.packages:
