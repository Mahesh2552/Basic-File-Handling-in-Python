import os

# -----------------------------------------
# Function to read and display file content
# -----------------------------------------
def read_file(filename):
    """
    Open the specified file in read mode and display its content.
    Since we validate the file exists before, this is an extra safety check.
    """
    if not os.path.isfile(filename):
        print(f"Error: '{filename}' does not exist anymore.")
        return

    with open(filename, "r") as file:
        print("\n--- File Content ---")
        print(file.read())
        print("--------------------")

# ------------------------------------
# Function to replace a word in a file
# ------------------------------------
def replace_word_in_file(filename, old_word, new_word):
    """
    Find all occurrences of old_word in the file and replace them with new_word.
    Handles FileNotFoundError and other exceptions.
    """
    try:
        # Read the current content of the file
        with open(filename, "r") as file:
            data = file.read()

        # Replace the old word with the new word
        updated_data = data.replace(old_word, new_word)

        # Write the updated content back to the file
        with open(filename, "w") as file:
            file.write(updated_data)

        print(f"Replaced '{old_word}' with '{new_word}' in '{filename}'.")
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")  # Handle missing file
    except Exception as e:
        print(f"An error occurred: {e}")  # Handle other unexpected errors


# Main function
def main():
    """
    Provides a menu for the user to:
    1. Read file content
    2. Find and replace words
    3. Exit the program
    """

    # Ask for filename until a valid file is provided
    while True:
        filename = input("Enter filename: ").strip()
        if os.path.isfile(filename):
            break
        else:
            print(f"File '{filename}' does not exist. Please enter a valid filename.")

    while True:
        # Display menu options
        print("\n--- File Handling Menu ---")
        print("1. Read File")
        print("2. Find and Replace Word")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            read_file(filename)  # Call function to read file
        elif choice == "2":
            old_word = input("Word to replace: ")
            new_word = input("New word: ")
            replace_word_in_file(filename, old_word, new_word)  # Replace words in file
        elif choice == "3":
            print("Exiting... ")  # Exit message
            break
        else:
            print("Invalid choice. Try again.")  # Invalid menu option


# Starter Function
if __name__ == "__main__":
    main()
