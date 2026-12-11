# 1. Write shopping list items into a new file ("w" mode creates or overwrites a file)
file = open("shopping_list.txt", "w")
file.write("Milk\n")
file.write("Eggs\n")
file.write("Bread\n")
file.close()  # Always close the file after writing

# 2. Read the full content of the file ("r" mode opens a file for reading)
file = open("shopping_list.txt", "r")
full_content = file.read()
print("--- Full File Content ---")
print(full_content)
file.close()

# 3. Append new items without deleting old content ("a" mode adds to the end)
file = open("shopping_list.txt", "a")
file.write("Apples\n")
file.write("Coffee\n")
file.close()

# 4. Read the updated file line by line using a for loop
file = open("shopping_list.txt", "r")
print("--- Reading Line by Line ---")
for line in file:
    print(line.strip())  # .strip() removes the extra newline character
file.close()