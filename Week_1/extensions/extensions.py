# get user input that will have an ending type that we need to print
filename = input("File name: ")
# make the input case insensitively and remove whitespace on each end
filename = filename.lower().strip()
# need to find the end of the string after the . and compare it to a list

if filename.endswith(".pdf"):
    print("application/pdf")
elif filename.endswith(".jpeg") | filename.endswith(".jpg"):
    print("image/jpeg")
elif filename.endswith(".gif"):
    print("image/gif")
elif filename.endswith(".png"):
    print("image/png")
elif filename.endswith(".txt"):
    print("text/plain")
elif filename.endswith(".zip"):
    print("application/zip")
else:
    print("application/octet-stream")

