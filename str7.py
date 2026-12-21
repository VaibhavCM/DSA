def replace(s):
    if s=="":
        return ""

    if s[0]=="o":
        return "*"+replace(s[1:])

    return s[0]+replace(s[1:])

s="horn"
print(replace(s))
    