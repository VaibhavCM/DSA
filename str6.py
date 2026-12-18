def space(str):
    if str=="":
        return ""

    if str[0]==" ":
        return space(str[1:])
    return str[0]+space(str[1:])
str="i love python"
print(space(str))