# Hash table using chaining
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]  # list of lists

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self.hash_function(key)
        # check if key already exists, update it
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        # otherwise, insert new key-value pair
        self.table[index].append((key, value))

    def search(self, key):
        index = self.hash_function(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

    def display(self):
        for i, chain in enumerate(self.table):
            print(f"Index {i}: {chain}")


# Example usage
ht = HashTable(5)
ht.insert("apple", 100)
ht.insert("banana", 200)
ht.insert("grape", 300)
ht.insert("orange", 400)
ht.insert("melon", 500)

ht.display()

print("\nSearch result for 'banana':", ht.search("banana"))
print("Search result for 'cherry':", ht.search("cherry"))
