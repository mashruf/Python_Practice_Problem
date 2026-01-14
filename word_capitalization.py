#  You are given a word. Your task is to make the first letter uppercase, and leave the rest of the letters exactly as they are
#  Input:
#  A single word with only English letters (uppercase or lowercase).
#  The word is non-empty and has at most 103 characters.

# Output:
# Print the word after changing just the first letter to uppercase.


def capitalize_word(word):
    return word.capitalize()

your_word = input("Enter the word: ")

if your_word.strip():
    print(capitalize_word(your_word))

else:
    print("Word can't be empty")

