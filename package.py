
class Package:
    """
    Represents a package to be delivered by WGUPS.
    Package object that holds all the basic information about a package.
    """

    def __init__(self, id, address, deadline, city, zip_code, weight, special_note):
        """
        Initializes an instance of a Package with all the basic information.
        :param id: the id of the package
        :param address: the address of the package
        :param deadline: the deadline for the package
        :param city: the city of the package
        :param zip_code: the zip code of the package
        :param weight: the weight of the package
        :param special_note: the special note for the package
        """

        self.id = id
        self.address = address
        self.deadline = deadline
        self.city = city
        self.zip = zip_code
        self.weight = weight
        self.status = "At hub"
        self.departure_time = None
        self.time_delivered = None
        self.special_note = special_note
