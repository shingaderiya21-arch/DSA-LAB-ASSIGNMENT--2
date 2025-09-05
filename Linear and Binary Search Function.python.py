# Linear Search Function
def linear_search(account_list, target):
    for account_id in account_list:
        if account_id == target:
            return True
    return False


# Binary Search Function
def binary_search(account_list, target):
    # Work on a sorted copy to preserve the original order
    sorted_list = sorted(account_list)

    low = 0
    high = len(sorted_list) - 1

    while low <= high:
        mid = (low + high) // 2
        if sorted_list[mid] == target:
            return True
        elif sorted_list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return False


# Sample customer account IDs
account_ids = [1023, 2045, 3011, 1500, 2988, 1234]

# Input: Account ID to search
target_id = int(input("Enter customer account ID to search: "))

# Linear Search
if linear_search(account_ids, target_id):
    print("Linear Search: Account ID found.")
else:
    print("Linear Search: Account ID not found.")

# Binary Search
if binary_search(account_ids, target_id):
    print("Binary Search: Account ID found.")
else:
    print("Binary Search: Account ID not found.")
