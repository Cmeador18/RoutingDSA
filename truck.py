import sys
from datetime import datetime, timedelta

from hashtable import HashTable
from package import Package


def calculate_distance(distance_matrix,
                       address_table: HashTable[str, int],
                       from_address: str,
                       to_address: str) -> float:
    """
    Calculates the distance between two addresses.
    :param distance_matrix: the distance matrix to be used to find the distance.
    :param address_table: the HashTable mapping string addresses to integer representing the index for distance matrix.
    :param from_address: the address the truck is currently at.
    :param to_address: the potential address the truck might go to next.
    :return: float representing the distance between the addresses.
    """
    current_index = address_table.lookup(from_address)
    next_index = address_table.lookup(to_address)

    if (current_index is None) or (next_index is None):
        print(f'One of address not found:\n {current_index}\n{next_index}')
        return -1  # tells deliver packages function that one of the indexes didn't work

    if distance_matrix is not None:
        if current_index > next_index:
            return distance_matrix[current_index][next_index]
        else:  # this is fine cause if same then order doesn't matter
            return distance_matrix[next_index][current_index]
    return -2  # tells deliver packages function that distance matrix must be None


class Truck:
    """
    Represents a delivery truck.
    Tracks state of packages on the truck, and uses nearest neighbor along with general delivery logic.
    """
    speed = 18
    hub = "4001 South 700 East"

    def __init__(self, packages: list['Package'], starting_time: datetime):
        """
        Initializes a new truck instance with a list of packages and a starting time.
        The truck starts at the hub and updates the mileage and state of packages on the truck as it delivers.
        :param packages: the list of packages in the truck.
        :param starting_time: the time at which the truck departs.
        """

        self.packages = packages
        self.current_address = self.hub
        self.next_address = "NONE"
        self.mileage = 0
        self.starting_time = starting_time
        self.current_time = starting_time
        self.distance_to_locations = []
        self.undelivered_packages = packages[:]

    # Remember realization that you are choosing a next address rather than next package
    def deliver_packages(self, package_table: HashTable[int, 'Package'],
                         distance_matrix, address_table: HashTable[str, int]) -> None:
        """
        Delivers packages and uses the nearest neighbor algorithm to greedily find the next closest address.
        Updates the delivery status of every package and records mileage and time management.
        :param package_table: the HashTable of all packages for constant time access of information.
        :param distance_matrix: the distance matrix for all addresses.
        :param address_table: the HashTable for constant time access of values for distance matrix.
        :return: None
        """
        # loop to set departure time for all packages in truck
        for package in self.packages:
            package.departure_time = self.starting_time

        #Create time for when the address update is set
        update_time = datetime.strptime("10:20 AM", "%I:%M %p").time()
        update_date_time = datetime.combine(self.starting_time.date(), update_time)

        # Outer loop for nearest neighbor
        while len(self.undelivered_packages) > 0:

            # If reached update time then fix package 9 information
            if self.current_time >= update_date_time:
                package_nine = package_table.lookup(9)
                package_nine.address = "410 S State St"
                package_nine.zip = "84111"
                package_nine.city = "Salt Lake City"

            # Sets/resets next address each run of outer loop to ensure previous address doesn't conflict
            self.next_address = ""

            # Sets/resets the distance to next to a huge number so that next address will be chosen first to start comparisons.
            distance_to_next = sys.float_info.max

            # Finds the next closest address out of all the undelivered packages left.
            for package in self.undelivered_packages:

                temp_distance = calculate_distance(distance_matrix,
                                                   address_table,
                                                   self.current_address,
                                                   package.address)

                if temp_distance == -1:
                    print("Indexes didn't work, distance -1")
                    sys.exit(1)
                elif temp_distance == -2: # If distance matrix is None, exit with error.
                    print("Address Table likely None.")
                    sys.exit(1)

                if temp_distance < distance_to_next:
                    self.next_address = package.address
                    distance_to_next = temp_distance

            # Truck delivers

            # added to list to keep track of distance per location for later queries
            self.distance_to_locations.append(distance_to_next)

            self.mileage += distance_to_next
            time_delta = timedelta(hours=(distance_to_next / self.speed))
            self.current_time += time_delta
            self.current_address = self.next_address
            self.complete_delivery(package_table)

        # WHEN DONE, GO BACK TO HUB
        self.next_address = self.hub
        hub_distance = calculate_distance(distance_matrix, address_table,
                                          self.current_address, self.next_address)
        self.mileage += hub_distance
        self.distance_to_locations.append(hub_distance)
        time_delta = timedelta(hours=(hub_distance / self.speed))
        self.current_time += time_delta
        self.current_address = self.next_address
        #print(f'Finished delivering: {self.current_time}')

    def complete_delivery(self, package_table: HashTable[int, 'Package']) -> None:
        """
        Completes delivery of all packages on the truck that go to this address.
        Updates the delivery status and time delivered of each package.
        :param package_table: HashTable of all packages to update package information in constant time.
        :return: None
        """

        # Ensures that all packages for this address are delivered together and updates package status.
        current_load = []
        for package in self.undelivered_packages:
            if self.current_address == package.address:
                temp_package = package_table.lookup(package.id)
                temp_package.status = "delivered"
                temp_package.time_delivered = self.current_time  # setting delivery time
                #print("Later Chief")
                current_load.append(package)
        for package in current_load:  # deliver all of current load
            self.undelivered_packages.remove(package)
