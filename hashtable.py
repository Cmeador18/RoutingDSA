from typing import Generic, TypeVar

from node import Node

K = TypeVar('K')
V = TypeVar('V')


def hasher(key:K):
    """
    Hashing function that turns a key into a hash value to be used by get_bucket().
    :param key: the key to be hashed.
    :return: the hash value to be used by get_bucket().
    """

    if isinstance(key, int):
        return key
    if isinstance(key, str):
        hash_value = 0
        for char in key:
            hash_value += ord(char) # Basic string hashing

        return hash_value
    raise TypeError('key must be an int or str')


class HashTable(Generic[K,V]):
    """
    Hash table implementation allowing generic key and value to be used.
    """

    def __init__(self, size):
        """
        Constructor for HashTable.
        :param size: the size of the inner list for the hash table.
        """
        self.size = size
        self.inner_list = [[]for _ in range(size)]

    def insert(self, key:K, value:V) -> None:
        """
        Method to insert a value into the hash table.
        :param key: the key inserted for the value.
        :param value: the value to be inserted.
        """

        bucket = self.inner_list[self.get_bucket(key)]

        for node in bucket:
            if node.key == key:
                node.value = value
                return
        bucket.append(Node(key, value))

    def get_bucket(self, key:K) -> int:
        """
        Method to get a specific bucket from the hash table.
        :param key: the key to be used to get the bucket.
        :return: integer representing the index for the bucket in the inner list.
        """
        return hasher(key) % self.size

    def lookup(self, key:K) -> V | None:
        """
        Method to get a specific value from the hash table using get_bucket().
        :param key:
        :return: the value or None if it does not exist.
        """
        bucket = self.inner_list[self.get_bucket(key)]

        if len(bucket) == 0:
            return None

        if bucket[0].key == key:
            return bucket[0].value
        else:
            for node in bucket:
                if node.key == key:
                    return node.value
        return None

    def remove(self, key:K):
        bucket = self.inner_list[self.get_bucket(key)]
        if len(bucket) == 1 and bucket[0].key == key:
            bucket.remove(bucket[0])
        elif len(bucket) != 0:
            for node in bucket:
                if node.key == key:
                    bucket.remove(node)
                    break

    def contains(self, key:K) -> bool:
        return self.lookup(key) is not None