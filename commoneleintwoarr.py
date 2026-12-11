# # Brute Force
# def common(nums1,nums2):
#     result = []
#     for i in range(len(nums1)):
#         for j in range(len(nums2)):
#             if nums1[i] == nums2[j]:
#                 result.append(nums1[i])

#     return result
# print(common([1,2,3,6,4,5],[9,8,4,6,2,1])

def common(nums1,nums2):

    nums1.sort()
    nums2.sort()
    first = 0
    second = 0
    result = []
    while first < len(nums1) and second < len(nums2):
        if nums1[first] > nums2[second]:
            second += 1
        elif nums1[first] < nums2[second]:
            first += 1
        else:
            result.append(nums1[first])
            first += 1
            second += 1

    return result
print(common([1,2,3,6,4,5],[9,8,4,6,2,1]))