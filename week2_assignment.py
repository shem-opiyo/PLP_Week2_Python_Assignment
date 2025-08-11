"""
This script demonstrates basic list operations in Python:
- Creating a list
- Adding, inserting, and extending elements
- Removing elements
- Sorting the list
- Finding the index of a specific value
"""
def main ():
    # Create an empty list
    my_list = []
    print('empty list:', my_list)

    # Append elements
    my_list.append(10)
    print('append 10 to the list to get:', my_list)
    my_list.append(20)
    print('append 20 to the list to get:', my_list)
    my_list.append(30)
    print('append 30 to the list to get:', my_list)
    my_list.append(40)
    print('append 40 to the list to get:', my_list)

    # Insert 15 at the second position (index 1)
    my_list.insert(1, 15)
    print ('Insert 15 into the second position to get: ',my_list)

    # Extend with another list
    my_list.extend([50, 60, 70])
    print('Extend my_list with the list "[50,60,70]" to get:', my_list)
    # Remove the last element
    my_list.pop()
    print ('Remove the last element to get:', my_list)

    # Sort in ascending order
    my_list.sort()
    print ('Sort my_list in ascending order to get:', my_list)

    # Find and print the index of value 30
    index_of_30 = my_list.index(30)
    print ('Index of 30 is:', index_of_30)
    

if __name__ == "__main__":
    main()

