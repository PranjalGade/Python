def reverse_string(string):
    reversed_str = ""                    #initially empty
    for char in string:
        reversed_str = char + reversed_str
    return reversed_str


reversed_string=(reverse_string("HelloWorld"))
print(reversed_string)