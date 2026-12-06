def isValidNumber(cardNumber):
    return cardNumber.isdigit() and len(cardNumber) in (13, 15, 16)


def getCheckSum(cardNumber):
    checkSum = 0
    reversedNumber = cardNumber[::-1]

    for digitIndex, digitChar in enumerate(reversedNumber):
        digitValue = int(digitChar)
        if digitIndex % 2 == 1:
            doubledValue = digitValue * 2
            if doubledValue > 9:
                doubledValue -= 9
            checkSum += doubledValue
        else:
            checkSum += digitValue

    return checkSum


def getCardType(cardNumber):
    if len(cardNumber) in (13, 16) and cardNumber.startswith("4"):
        return "Visa"
    if len(cardNumber) == 15 and cardNumber.startswith(("34", "37")):
        return "American Express"
    if len(cardNumber) == 16 and cardNumber.startswith(("51", "52", "53", "54", "55")):
        return "Master Card"
    return "Invalid"


rawCardNumber = input("Введите номер банковской карты: ").strip()

if isValidNumber(rawCardNumber) and getCheckSum(rawCardNumber) % 10 == 0:
    print(getCardType(rawCardNumber))
else:
    print("Invalid")