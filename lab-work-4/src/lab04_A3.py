packets = input("Введите последовательность пакетов (из 0 и 1, длина >= 5): ")

if len(packets) < 5:
    print("Ошибка: длина строки должна быть не меньше 5 символов")
elif not all(char in '01' for char in packets):
    print("Неверный ввод. Используйте только символы '0' и '1'")
else:
    totalPackets = len(packets)
    lostPackets = packets.count('0')

    maxZeros = 0
    currentZeros = 0
    for packet in packets:
        if packet == '0':
            currentZeros += 1
            if currentZeros > maxZeros:
                maxZeros = currentZeros
        else:
            currentZeros = 0

    lossPercentage = (lostPackets / totalPackets) * 100

    if lossPercentage <= 1:
        linkQuality = "отличное"
    elif lossPercentage <= 5:
        linkQuality = "хорошее качество"
    elif lossPercentage <= 10:
        linkQuality = "удовлетворительное качество"
    elif lossPercentage <= 20:
        linkQuality = "плохое качество"
    else:
        linkQuality = "критическое состояние сети"

    print(f"Общее количество пакетов: {totalPackets}")
    print(f"Количество потерянных пакетов: {lostPackets}")
    print(f"Длина самой длинной последовательности потерянных пакетов: {maxZeros}")
    print(f"Процент потерь: {lossPercentage:.1f}%")
    print(f"Качество связи: {linkQuality}")