# You are given a list of words. If a word is longer than 10 characters, shorten it using the following rule:

# Keep the first letter

# Count how many letters are between the first and last letter

# Add the last letter

# For example:

# "localization" → "l10n" (because there are 10 letters between 'l' and 'n')

# "word" → stays "word" (since it’s not longer than 10)

# 📥 Input
# The first line contains an integer n (1 ≤ n ≤ 100) — the number of words.

# The next n lines each contain one word made of lowercase English letters.
# Each word's length is between 1 and 100.

# 📤 Output
# Print n lines — each line is either the original word (if it's 10 characters or less), or its shortened form.


#Input
# 4
# word
# localization
# internationalization
# pneumonoultramicroscopicsilicovolcanoconiosis

# output
# word
# l10n
# i18n
# p43s


def short_the_word(word):
    if len(word) > 10:
        
        firt_letter = word[0]
        last_letter = word[-1]

        totol_letter_between = len(word[1:])-1

        print(f"{firt_letter}{totol_letter_between}{last_letter}")

    else:
        print(word)

    
all_words = []

try:
    number_of_words = int(input("How many words you want to enter?(Integer only) : "))
except ValueError as e:
    print("Enter a number")
else:
    for i in range(1, number_of_words+1):
        word = (input(f"Enter word no. {i}: ")).strip()

        if word:
            short_the_word(word)
        else:
            print("Input can't be empty")


    



    
