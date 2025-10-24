import csv
from datetime import datetime

from hashtable import HashTable
from package import Package


class Reader:
    """
    Handles reading and extracting data from CSV files for packages, addresses, and distances.
    Creates the list of addresses in the same order as in the distance table. This is vital for
    the distance matrix to correspond with the list of addresses for constant time distance lookup.
    """

    def __init__(self):
        """
        Initializes containers for the addresses, distance matrix, and the HashTable of packages to be
        later extracted from files and populated.
        """

        self.addresses = []
        self.distance_table = []
        self.packages = HashTable(40)

    def get_packages(self, file_path: str) -> None:
        """
        Extracts package data from a CSV file and puts it into a hash table.
        Also ensures the data is passed in the correct form, including time and special case for package 9.
        :param file_path: path to the package CSV file to be extracted.
        """

        try:
            with open(file_path, 'r', newline='') as csvfile:
                reader = csv.reader(csvfile, delimiter=',')

                # Skip first two rows
                next(reader)
                next(reader)

                for row in reader:
                    # Convert times to datetime objects with today as the day. Uses 5:00 PM for EOD.
                    if row[5].strip() == "EOD":
                        temp_deadline = datetime.strptime("5:00 PM", '%I:%M %p').time()
                    else:
                        temp_deadline = datetime.strptime(row[5], '%I:%M %p').time()
                    deadline_datetime = datetime.combine(datetime.today(), temp_deadline)

                    # Create package object and populate with proper types
                    package = Package(
                        int(row[0]),  # ID
                        row[1],  # Address
                        deadline_datetime,
                        row[2],  # City
                        row[4],  # Zip
                        float(row[6]),  # Weight
                        row[7].strip())  # Special Note

                    delayed_packages_id = 9
                    # Sets package #9 and delayed packages to "delayed"
                    if package.id == delayed_packages_id:
                        package.status = "delayed"

                    # Inserts package into the hash table
                    self.packages.insert(package.id, package)


        except FileNotFoundError:
            print("File not found")

    def get_distance_table_and_addresses(self, file_path: str) -> None:
        """
        Extracts distance matrix and addresses from a CSV file and populates the distance table and addresses.
        The distance table is stored as a 2D list corresponding to the address list being created.
        :param file_path: path to the distance CSV file to be extracted.
        """

        self.addresses = []
        self.distance_table = []

        try:
            with open(file_path, 'r', newline='') as csvfile:
                reader = csv.reader(csvfile, delimiter=',')

                # Read and store the first row which is the list of addresses, getting rid of blank first cell.
                self.addresses = next(reader)[1:]

                # Read and store the remaining rows, always skipping first cell, as it is the vertical list of addresses.
                self.distance_table = [
                    [
                        float(value.strip()) if value.strip() != "" else None for value in row[1:]
                    ]
                    for row in reader
                ]

        except FileNotFoundError:
            print("File not found")

                # Initial version that does the same thing just looked less clean
                #
                # for i, row in enumerate(reader):
                #     if i == 0:
                #         self.addresses = row[1:]  # ignore first value
                #     else:
                #         temp_row = []
                #         for value in row[1:]:
                #             temp_value = value.strip()
                #             if temp_value != "":
                #                 temp_row.append(float(temp_value))
                #             else:
                #                 temp_row.append(None)  # when empty cell
                #
                #         self.distance_table.append(temp_row)

