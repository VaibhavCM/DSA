def palindrome(str):
    char = list(str)

    first = 0
    last = len(str)-1

    while first < last:
        if char[first] == char[last]:
            first += 1
            last -= 1

        else:
            return False
    return True

print(palindrome("naman"))