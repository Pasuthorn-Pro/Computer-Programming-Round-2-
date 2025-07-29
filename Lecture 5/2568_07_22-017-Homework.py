def format_strings(*args):
    formatted_string = "".join(args)
    return formatted_string.upper()

result = format_strings("Hello", "world", "this", "is", "a", "test")
print(result)

result = format_strings("Python", "is", "fun")
print(result)

result = format_strings("Hello world")
print(result)