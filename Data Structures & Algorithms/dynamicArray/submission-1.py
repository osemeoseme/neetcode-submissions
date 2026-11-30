class DynamicArray:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.length = 0
        self.arr = [0] * capacity

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    # should we substitute the old valude of n with 0?
    # or all other elements to the right should fill that void and move left?
    def pushback(self, n: int) -> None:

        if self.length == self.capacity:
            self.resize()

        self.arr[self.length] = n
        self.length += 1

    def popback(self) -> int:
        if self.length > 0:
            self.length -= 1

        return self.arr[self.length]

    # complexity is O(n)?
    def resize(self) -> None:
        self.capacity = self.capacity * 2

        # create an intermediate array to hold old elements
        arr_temp = self.arr

        # create a new array with capacity * 2
        self.arr = [0] * self.capacity

        # move all elements from the old array into the new one
        for i in range(self.length):
            self.arr[i] = arr_temp[i]

    def getSize(self) -> int:
        # return the length
        return self.length

    def getCapacity(self) -> int:
        # return the capacity
        return self.capacity