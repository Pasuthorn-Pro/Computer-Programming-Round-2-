filename = input("Enter a fliename: ")
try:
    infile = open(filename, "r")
    contents = infile.read()
    print(contents)
    infile.close()
except IOError:
    print("An Error occured trying to read")
    print("The File", filename)

print("End of program")