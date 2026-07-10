# linear Search
# how it work
# 1. start with array move form left to right searching for element
# 2. compare each element with the target element
# Time: O(n) || Space: O(1)


def linear_search(array, target):
    found = False
    for element in array:
        if element == target:
            print("found")
            found = True
            break

    if found == False:
        print("not Found")




# Test
array = [1,4,5,6,7,8,9]
target = 8

linear_search(array, target)
