def format_strings(*args):
    result = ""
    for item in  args: 
        result += item.replace(" ","-")
    return result.upper()

#ตัวอย่าง
result = format_strings("Hello","world","this","is","a","test")
print(result)

result = format_strings("Python","is","fun")
print(result)

result = format_strings("Hello world")
print(result)