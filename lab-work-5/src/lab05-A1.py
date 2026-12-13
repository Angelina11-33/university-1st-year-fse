def removeParentheses(text: str) -> str:
    resultText = text
    while True:
        openIndex = resultText.rfind("(")
        if openIndex == -1:
            break
        closeIndex = resultText.find(")", openIndex)
        if closeIndex == -1:
            break
        fragment = resultText[openIndex : closeIndex + 1]
        resultText = resultText.replace(fragment, "", 1)

    words = resultText.split()
    cleaned = list()
    for word in words:
        cleaned.append(word)
    return " ".join(cleaned)


sampleText = ("Падал (куда он там падал) прошлогодний (значит очень старый) снег (а почему не дождь)()(()).")
print("Исходный текст:", sampleText)
print("Укороченный текст:", removeParentheses(sampleText))
