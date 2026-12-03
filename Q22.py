def largest_in_list(lst):
    largest = lst[0]
    for item in lst:
        if item > largest:
            largest = item
    return largest

print("Largest:", largest_in_list([14, 67, 23, 89, 5]))