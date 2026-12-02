# Program: Copy File Content

# Create source file
with open("source.txt", "w") as file:
    file.write("Welcome to Python Programming.\n")
    file.write("File Handling is easy to learn.\n")
    file.write("This is a file copying program.")

# Read source file
with open("source.txt", "r") as source:
    content = source.read()

# Copy content into destination file
with open("destination.txt", "w") as destination:
    destination.write(content)

# Display destination file content
with open("destination.txt", "r") as file:
    print("Copied File Content:")
    print(file.read())

print("File copied successfully.")