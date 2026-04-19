# Exercise 2: File Handling

# 1. Create and write to file
try:
    message = input("Enter a short note/message: ")

    with open("notes.txt", "w") as file:
        file.write(message + "\n")

    print("\nMessage saved to notes.txt")

except Exception as e:
    print("Error while writing to file:", e)

# 2. Read file
try:
    print("\nReading file content:")
    with open("notes.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("Error: notes.txt not found.")
except Exception as e:
    print("Error while reading file:", e)

# 3. Append new data
try:
    new_note = input("\nEnter another note to append: ")

    with open("notes.txt", "a") as file:
        file.write(new_note + "\n")

    print("\nUpdated file content:")
    with open("notes.txt", "r") as file:
        updated_content = file.read()
        print(updated_content)

except Exception as e:
    print("Error while appending to file:", e)