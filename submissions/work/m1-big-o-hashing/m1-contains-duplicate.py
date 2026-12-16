def contains_duplicate(nums):
    # Store numbers that we have already seen
    seen = set()

    for num in nums:
        # Check whether the number already exists
        if num in seen:
            return True

        # Add the number to the set
        seen.add(num)

    return False


print(contains_duplicate([1, 2, 3, 1]))
print(contains_duplicate([1, 2, 3, 4]))
