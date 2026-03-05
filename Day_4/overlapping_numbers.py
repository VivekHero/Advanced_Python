def overlapping(l1, l2):
    for item in l1:
        if item in l2:
            return True

    return False

numbers = [1, 2, 3, 4, 5]
even = [0, 8, 6, 2, 4]
greater_than_10 = [11, 12, 13, 13, 14, 15]
print("Numbers are present in both lists: ",(overlapping(numbers, even)))
print("Numbers are present in both lists: ",(overlapping(numbers, greater_than_10)))