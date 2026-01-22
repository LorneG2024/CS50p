# Thinking this faces is similar to playback.py but instead of replacing spaces you replace faces
# text = input("I will repeat what you say but slower, what is it? ")
# str method replace, i was thinking it would be some loop function
# text = text.replace(" ", "...")
# print text with the changed faces into ...
# print(text)
def main():
    text = input("Text updater 2024, what do you want to update? ")
    print(convert(text))


def convert(str):
    return str.replace(":)", "🙂").replace(":(", "🙁")


main()
