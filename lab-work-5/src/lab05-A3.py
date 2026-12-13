def acronym(text: str) -> str:
    words = text.split()
    letters = list()
    for word in words:
        if len(word) >= 3:
            letters.append(word[0].upper())
    return "".join(letters)


print(acronym("New York City"))
print(acronym("Yanka Kupala State University of Grodno"))
