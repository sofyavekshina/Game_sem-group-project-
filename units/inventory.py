from items import items


class Inventory:
    def __init__(self, maxcapacity: float):
        self.l = []
        self.maxcapacity = maxcapacity
        self.carried = 0

    def add_item(self, i: items.AbstractItem):
        if i.mass + self.carried > self.maxcapacity:
            return False
        self.l.append(i)
        self.carried += i.mass
        return True

    def add_items(self, l: list[items.AbstractItem]):
        for i in l:
            if not self.add_item(i):
                return False
        return True
