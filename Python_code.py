def find_sum():
    lst =[5,7,4,3,9,8,19,21]
    lst.sort()
    sum1 = 17
    left = 0
    right = len(lst)-1
    while left < right:
        if lst[left] + lst[right] == sum1:
            return lst[left], lst[right]
        elif lst[left] + lst[right] < sum1:
            left = left+1
        elif lst[left] + lst[right] > sum1:
            right = right-1
    return None
print(find_sum())