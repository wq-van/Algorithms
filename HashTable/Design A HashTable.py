class MyHashMap:

    def __init__(self):
        # Use an arrary to implement a hashmap
        # Use module for hashing
        # Use chaining for collision resolution
        # We can keep array size of 1000,
        self.arr = [[] for _ in range(1000)]
        self.slot_size = 1000

    def put(self, key: int, value: int) -> None:
        # calculate the slot
        slot = key % self.slot_size
        # in case this key already exist, flush the existing key value in the hashmap
        self.remove(key)
        self.arr[slot].append((key, value))

    def get(self, key: int) -> int:
        # calculate the slot
        slot = key % self.slot_size
        # iterate through the array to get the key value pair 
        for k, v in self.arr[slot]:
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        slot = key % self.slot_size
        ls = self.arr[slot]
        # iterate over the list to remove the key value pair
        for i in range(len(ls)):
            if key == ls[i][0]:
                self.arr[slot] = ls[:i] + ls[i+1:]
                return
        
            
            

            



# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)