def mid(s):
    m = len(s) // 2
    if len(s) % 2 == 0:
        return s[m-1:m+1]
    return s[m]
print(mid("abcde")) 
print(mid("abcdef"))