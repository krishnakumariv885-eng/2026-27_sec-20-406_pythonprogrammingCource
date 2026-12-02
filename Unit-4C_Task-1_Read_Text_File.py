# Program: Read Text File

# Create and write data into a text file
file = open("sample.txt", "w")
file.write("Welcome to Python Programming.\n")
file.write("File Handling is easy to learn.\n")
file.write("This is a text file example.")
file.close()

# Read data from the text file
file = open("sample.txt", "r")

content = file.read()

print("File Content:")
print(content)

file.close()

print("File reading completed successfully.")