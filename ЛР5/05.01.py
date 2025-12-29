def find_pair(times, target):
    left = 0
    right = len(times) - 1

    while left < right:
        s = times[left] + times[right]

        if s == target:
            return times[left], times[right]
        elif s < target:
            left += 1
        else:
            right -= 1
    return None

times = [10, 20, 30, 40, 50]
target = 40
print(find_pair(times, target))


