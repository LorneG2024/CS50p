# Prompt used for input and make the separator ... instead of spaces
# however it doesn't change the start or end spaces, just middle
# Need to split or figure out a method to change spaces to ... might be a string method
text = input("I will repeat what you say but slower, what is it? ")

# Glad I found the str method replace, i was thinking it would be some loop function
text = text.replace(" ", "...")

#print text with the changed spaces into ...
print(text)

