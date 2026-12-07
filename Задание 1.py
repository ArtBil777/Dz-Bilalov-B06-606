def move_zeros(a):
    r = []
    z = 0
    for number in a:
        if number == 0:
            z += 1
        else:
            r.append(number)
    for i in range(z):
        r.append(0)
    return r
assert move_zeros([0, 3, 0, -1, 5]) == [3, -1, 5, 0, 0]
assert move_zeros([1, 2, 3]) == [1, 2, 3]
assert move_zeros([0, 0]) == [0, 0]
assert move_zeros([-2, 0, -2, 0]) == [-2, -2, 0, 0]
assert move_zeros([]) == []

source = [0, 1, 0]
result = move_zeros(source)
assert source == [0, 1, 0]
assert result is not source