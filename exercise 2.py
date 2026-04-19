# Exercise 2: File Handling

def write_note():
    try:
        message = input("Enter a short note/message: ")
        with open("notes.txt", "w") as file:
            file.write(message + "\n")
        print("Note saved successfully!\n")
    except Exception as e:
        print("Error writing to file:", e)


def read_note():
    try:
        with open("notes.txt", "r") as file:
            content = file.read()
        print("File Content:")
        print(content)
    except FileNotFoundError:
        print("Error: notes.txt not found.")
    except Exception as e:
        print("Error reading file:", e)


def append_note():
    try:
        new_note = input("Enter another note: ")
        with open("notes.txt", "a") as file:
            file.write(new_note + "\n")
        print("Note appended successfully!\n")
    except Exception as e:
        print("Error appending to file:", e)


def display_updated():
    try:
        with open("notes.txt", "r") as file:
            content = file.read()
        print("Updated File Content:")
        print(content)
    except FileNotFoundError:
        print("Error: notes.txt not found.")
    except Exception as e:
        print("Error reading file:", e)


# Run the program
write_note()
read_note()
append_note()
display_updated()