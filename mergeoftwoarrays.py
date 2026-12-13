def mergetwoarrays(nums1,nums2):
    first = 0
    second = 0
    result = []

    while first < len(nums1) and second < len(nums2):
        if nums1[first] < nums2[second]:
            result.append(nums1[first])
            first += 1
        else:
            result.append(nums2[second])
            second += 1

    while first < len(nums1):
        result.append(nums1[first])
        first += 1
    while second < len(nums2):
        result.append(nums2[second])
        second += 1

    return result
print(mergetwoarrays([1, 3, 5, 7], [2, 4, 6, 8]))
        