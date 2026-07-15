def count_words(filename):
    try:
        with open(filename,encoding="utf-8",errors="ignore") as file_obj:
            contents = file_obj.read()

    except FileNotFoundError:
        msg = "Sorry file " + filename + " Not exists"
        print(msg)
    else:
        words = contents.split()
        num_words = len(words)
        print("The file " + filename + " Has about " + str(num_words) + " words")

filename = ['alice.txt','sharad.txt','harsh.txt']
for file in filename:
    count_words(file)
