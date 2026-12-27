# --- Task 2: Menu-Driven Phone Book ---
phone_book = {}

def add_contact():
    name = input("Enter contact name: ").strip()
    if name in phone_book:
        print("Contact already exists!")
    else:
        number = input("Enter phone number: ").strip()
        phone_book[name] = number
        print(f"Contact '{name}' added successfully.")

def search_contact():
    name = input("Enter name to search: ").strip()
    if name in phone_book:
        print(f"{name}: {phone_book[name]}")
    else:
        print("Contact not found.")

def update_contact():
    name = input("Enter name to update: ").strip()
    if name in phone_book:
        number = input("Enter new phone number: ").strip()
        phone_book[name] = number
        print(f"Contact '{name}' updated successfully.")
    else:
        print("Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ").strip()
    if name in phone_book:
        del phone_book[name]
        print(f"Contact '{name}' deleted successfully.")
    else:
        print("Contact not found.")

while True:
    print("\n--- Phone Book Menu ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Number")
    print("4. Delete Contact")
    print("5. Exit")
    
    choice = input("Choose an option (1-5): ").strip()
    
    if choice == '1':
        add_contact()
    elif choice == '2':
        search_contact()
    elif choice == '3':
        update_contact()
    elif choice == '4':
        delete_contact()
    elif choice == '5':
        print("Exiting Phone Book. Goodbye!")
        break
    else:
        print("Invalid choice! Please select between 1 and 5.")

# --- Task 3: Sentence Analyzer Function ---
import string

def analyze_sentence(sentence):
    cleaned = sentence.translate(str.maketrans('', '', string.punctuation)).lower()
    words = cleaned.split()
    
    if not words:
        return 0, "", {}
    
    total_words = len(words)
    longest_word = max(words, key=len)
    
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
        
    return total_words, longest_word, word_count

sample_text = input("\nEnter a sentence: ")
count, longest, frequency = analyze_sentence(sample_text)

print("\nTotal number of words:", count)
print("Longest word:", longest)
print("Word frequency:", frequency)
