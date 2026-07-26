class AccountRegistry:
    def __init__(self):
        self.by_number = {} # number -> Account (O(1) find)
        self.order = [] # insertion order for listing

    def add(self, acc):
        self.by_number[acc.account_number] = acc
        self.order.append(acc.account_number)

    def find(self, number):
        return self.by_number.get(number) # O(1)

