def water(height):
    left,right = 0 , len(height)-1
    best = 0
    while left < right :
        h = min(height[left],height[right])
        value = h * (right-left)
        best = max(best,value)

        if height[left] < height[right]:
            left+=1
        else:
            right-=1
    return best

print(water([1,8,6,2,5,4,8,3,7]))