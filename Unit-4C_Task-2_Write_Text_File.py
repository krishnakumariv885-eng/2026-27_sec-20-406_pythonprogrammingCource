# Program: Write Text File

# Open file in write mode
file = open("sample.txt", "w")

# Write data into the file
file.write("Welcome to Python Programming.\n")
file.write("This is a file handling program.\n")
file.write("Writing data into a text file is easy.")

# Close the file
file.close()

print("Data written successfully into the file.")

# Read the file to display its content
file = open("sample.txt", "r")

print("\nFile Content:")
print(file.read())

file.close()

print("Program completed successfully.")