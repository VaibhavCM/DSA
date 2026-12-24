def vowels(s):
    if s=="":
        return 0
    if s[0] in "aeiou":
        return 1+vowels(s[1:])

    return vowels(s[1:])
print(vowels("vaibhav"))