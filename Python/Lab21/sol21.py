import os
def setup_sample_document(filename):
    if not os.path.exists(filename):
        sample_text = (
            "Artificial Intelligence is transforming modern industries.\n"
            "Python provides powerful libraries for text processing and data"
            " analysis.\n"
            "Developers use file handling to store and retrieve persistent"
            " records.\n"
            "Modular programming ensures code is clean, reusable, and easy to"
            " maintain."
        )
        with open(filename, "w", encoding="utf-8") as file:
            file.write(sample_text)
def get_document_statistics(filename):
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    lines = content.splitlines()
    line_count = len(lines)
    word_count = len(content.split())
    char_count = len(content)
    return (line_count, word_count, char_count)
def display_document(filename):
    print(f"--- Document Preview ({filename}) ---")
    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            print(f"{line_number} | {line.rstrip()}")
def main():
    filename = "document.txt"
    setup_sample_document(filename)

    print("========================================")
    print("        DOCUMENT STATISTICS ANALYZER    ")
    print("========================================")

    while True:
        print("\nSelect an operation:")
        print("1. Calculate Document Statistics")
        print("2. Display Document Content")
        print("3. Exit")
        choice = input("\nEnter choice (1-3): ").strip()
        if choice == "1":
            if not os.path.exists(filename):
                print(f"Error: '{filename}' not found.")
                continue
            lines, words, chars = get_document_statistics(filename)
            print("----------- DOCUMENT REPORT -----------")
            print(f"Target File      : {filename}")
            print(f"Total Lines      : {lines}")
            print(f"Total Words      : {words}")
            print(f"Total Characters : {chars}")
            print("---------------------------------------")

        elif choice == "2":
            if not os.path.exists(filename):
                print(f"Error: '{filename}' not found.")
                continue
            display_document(filename)

        elif choice == "3":
            print("Thank you for using Document Statistics Analyzer. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()