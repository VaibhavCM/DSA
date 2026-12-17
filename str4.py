def character(s):
    if len(s)==0:
        return
    print(s[0])
    character(s[1:])

print(character("cat"))