class StackIterator:
    def __init__(self, items):
        self.items = items.copy()
        self.index = len(self.items) - 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.index < 0:
            raise StopIteration
        value = self.items[self.index]
        self.index -= 1
        return value
class Stack:
    def __init__(self, iterable=None):
        self.items = list(iterable) if iterable is not None else []
    def push(self, value):
        self.items.append(value)
    def pop(self):
        if not self.items:
            raise IndexError("Стек пуст")
        return self.items.pop()
    def peek(self):
        if not self.items:
            raise IndexError("Стек пуст")
        return self.items[-1]
    def __len__(self):
        return len(self.items)
    def __bool__(self):
        return len(self.items) > 0
    def __contains__(self, value):
        return value in self.items
    def __repr__(self):
        return f"Stack({self.items})"
    def __iter__(self):
        return StackIterator(self.items)
s = Stack([1, 2, 3])
assert len(s) == 3
assert bool(s) is True
assert s.peek() == 3
assert s.push(4) is None
assert s.pop() == 4
assert list(s) == [3, 2, 1]
assert list(s) == [3, 2, 1]
assert 2 in s
assert 9 not in s
assert repr(s) == "Stack([1, 2, 3])"
first = iter(s)
second = iter(s)
assert next(first) == 3
assert next(first) == 2
assert next(second) == 3
assert next(first) == 1
empty = Stack()
assert not empty
for operation in (empty.pop, empty.peek):
    try:
        operation()
    except IndexError:
        pass
    else:
        raise AssertionError
source = [10, 20]
copy = Stack(source)
source.append(30)
assert list(copy) == [20, 10]