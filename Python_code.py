# 1. Two Sum
def find_sum():
    lst =[5,7,4,3,9,8,19,21]
    lst.sort()
    sum1 = 17
    left = lst[0]
    right = lst[-1]
    while left < right:
        if left + right == sum1:
            return left, right
        elif left + right < sum1:
            left = lst[lst.index(left) + 1]
        else:
            right = lst[lst.index(right) - 1]
    return None
print(find_sum())