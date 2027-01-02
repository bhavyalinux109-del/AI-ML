def selection_sort_passes(nums: list[int]) -> list[list[int]]:
    """
    nums: list[int]

    Returns list[list[int]]: the list after each pass of selection sort.
    """
    steps = []
    for i in range(len(nums)-1):
        smallest = i 
        for j in range(i+1, len(nums)):
            if nums[j] < nums[smallest]:
                smallest = j
        nums[i], nums[smallest] = nums[smallest], nums[i]
        steps.append(nums[:])

    return steps
