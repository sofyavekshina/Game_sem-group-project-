'''Инвентарь'''
from items import items


class Inventory:
    '''инвентарь'''
    def __init__(self, maxcapacity: float):
        self.l = []
        self.maxcapacity = maxcapacity
        self.carried = 0

    def add_item(self, i: items.AbstractItem):
        '''добавить элемент

        Args:
            i (items.AbstractItem): элемент, который добавляем

        Returns:
            bool: успешно ли добавлен
        '''
        if i.mass + self.carried > self.maxcapacity:
            return False
        self.l.append(i)
        self.carried += i.mass
        return True

    def add_items(self, l: list[items.AbstractItem]):
        '''добавить элементы

        Args:
            l (list[items.AbstractItem]): список элементов, которые нужно добавить

        Returns:
            bool: успешно ли добавили
        '''
        for i in l:
            if not self.add_item(i):
                return False
        return True
