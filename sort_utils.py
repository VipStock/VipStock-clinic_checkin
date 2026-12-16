# Author: Elizabeth Stockbauer
# Sorting algorithm: selection sort


def selection_sort(items, key_func):
    #Returns a NEW sorted list. key_func picks the value to compare

    sorted_items = list(items)  # copy so the original is not changed

    for i in range(len(sorted_items) - 1):
        # Finds the index of the smallest remaining element
        index_smallest = i
        for j in range(i + 1, len(sorted_items)):
            if key_func(sorted_items[j]) < key_func(sorted_items[index_smallest]):
                index_smallest = j

        # Swap the smallest element into position i
        temp = sorted_items[i]
        sorted_items[i] = sorted_items[index_smallest]
        sorted_items[index_smallest] = temp

    return sorted_items
