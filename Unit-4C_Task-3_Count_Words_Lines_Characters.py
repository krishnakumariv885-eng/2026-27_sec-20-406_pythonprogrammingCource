# Program: Count Words, Lines and Characters

# Create and write data into a text file
file = open("sample.txt", "w")

file.write("Welcome to Python Programming.\n")
file.write("File Handling is easy to learn.\n")
file.write("Python is a powerful language.")

file.close()

# Open file in read mode
file = open("sample.txt", "r")

content = file.read()

# Count lines, words and characters
lines = content.splitlines()
words = content.split()
characters = len(content)

print("File Content:")
print(content)

print("\nNumber of Lines:", len(lines))
print("Number of Words:", len(words))
print("Number of Characters:", characters)

file.close()

print("Program completed successfully.")