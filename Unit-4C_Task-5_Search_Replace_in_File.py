# Program: Search and Replace in File

# Create and write data into a text file
with open("sample.txt", "w") as file:
    file.write("Python is a programming language.\n")
    file.write("Python is easy to learn.\n")
    file.write("Python is very popular.")

# Read file content
with open("sample.txt", "r") as file:
    content = file.read()

print("Original File Content:")
print(content)

# Get search and replace words
search_word = input("\nEnter word to search: ")
replace_word = input("Enter word to replace: ")

# Replace the word
new_content = content.replace(search_word, replace_word)

# Write updated content into file
with open("sample.txt", "w") as file:
    file.write(new_content)

# Display updated content
print("\nUpdated File Content:")
print(new_content)

print("\nSearch and replace completed successfully.")