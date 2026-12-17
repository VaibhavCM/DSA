def removea(s):
    if len(s)==0:
        return ""
    if s[0]=="a":
        return removea(s[1:])
    return s[0] + removea(s[1:])
print(removea("banana"))