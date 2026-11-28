print("================================")
print("         WORD COUNTER")
print("================================")

sentence = input("Enter a sentence: ")

words = sentence.split()

word_count = len(words)
character_count = len(sentence)

print("\n========== RESULT ==========")

print("Your sentence:", sentence)
print("Total words:", word_count)
print("Total characters:", character_count)

print("============================")