def count(s):
    if len(s)==0:
        return 0
    return 1 + count(s[1:])
print(count("hello"))