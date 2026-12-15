def original(s):
    if len(s)>=1:
        return s
    return original(s[1:])+s[0]
print(original("hello"))