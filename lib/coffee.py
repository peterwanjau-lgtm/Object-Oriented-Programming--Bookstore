 #!/usr/bin/env python3


class Coffee:
    """A coffee sold at the bookstore."""

    def __init__(self, size, price):
        self._size = None
        self.size = size  # goes through the setter
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in ("Small", "Medium", "Large"):
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        print("This coffee is great, here\u2019s a tip!")
        self.price += 1