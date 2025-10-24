from typing import Generic, TypeVar

K = TypeVar('K')
V = TypeVar('V')

class Node(Generic[K,V]):
    """
    Class Node for holding a key value pair to be used in the hash table.
    This helps with separate chaining to handle hash collisions.
    """

    def __init__(self, key:K, value:V):
        """
        Constructor that initializes an instance of Node.
        :param key: the key to be hashed.
        :param value: the value corresponding to the key.
        """

        self.key = key
        self.value = value

