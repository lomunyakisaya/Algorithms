try:
    with open("myfile.txt", "w")as f:
        data = "My name is Isaya"
        f.write(data)
except FileNotFoundError:
    print("File not Found!")

try:
    with open("myfile.txt", "r") as file:
        while True:
            data = file.readline()
            print(data)
            if not data:
                break
except FileNotFoundError:
        print("File not found. Please check the file path and try again.")
finally:
    file.close()
print("Excecution Successfully.")