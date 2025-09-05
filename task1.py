file = None
try:
    file = open("sample.txt")
    print("Reading file content:")
    i = 1
    for line in file:
        print(f"line{i}: ",line, end = '')
        i += 1
except:
    print("Error: The file 'sample.txt' was not found.")
finally:
    if file:
        file.close()
