"""
100 Characters
Welcome to the 100th Daily Coding Challenge!

Given a string, repeat its characters until the result is exactly 100 characters long.
If your repetitions go over 100 characters, trim the extra so it's exactly 100.
"""
def one_hundred(chars):
    length = len(chars)
    d = 100 // length
    return (chars * (d + 1))[:100]

l = one_hundred("daily challenges ")
print(l, len(l))