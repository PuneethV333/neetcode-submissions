class MyHashSet:

    def __init__(self):
        self.arr = []

    def add(self, key: int) -> None:
        if key not in set(self.arr):
            self.arr.append(key)
        # return null

    def remove(self, key: int) -> None:
        if key in set(self.arr):
            self.arr.remove(key)
        # return null

    def contains(self, key: int) -> bool:
        return key in set(self.arr)


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)