# Count the number of words from a given sentence

def count_word(sentence):

    sentence = len(sentence.split(" "))

    return sentence


your_sentence = input("Enter a sentence: ")

if type(your_sentence) == str:
    print(count_word(your_sentence))

else:
    print("Only string is allowed!")



