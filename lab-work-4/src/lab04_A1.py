import random
import time

while True:
    try:
        totalQuestions = int(input("Введите количество примеров: "))
        if totalQuestions > 0:
            break
        else:
            print("Пожалуйста, введите положительное целое число!")
    except ValueError:
        print("Пожалуйста, введите целое число!")

correctAnswers = 0
totalTime = 0.0

for questionIndex in range(1, totalQuestions + 1):
    firstNumber = random.randint(2, 9)
    secondNumber = random.randint(2, 9)
    print(f"\nВопрос {questionIndex}/{totalQuestions}")

    startTime = time.time()

    while True:
        try:
            userAnswer = int(input(f"{firstNumber} * {secondNumber} = "))
            break
        except ValueError:
            print("Пожалуйста, введите целое число!")

    timeSpent = time.time() - startTime
    totalTime += timeSpent

    if userAnswer == firstNumber * secondNumber:
        correctAnswers += 1
        print(f"Верно! (Время: {timeSpent:.1f} сек)")
    else:
        print(f"Неверно! Правильно: {firstNumber * secondNumber} (Время: {timeSpent:.1f} сек)")

avgTime = totalTime / totalQuestions
percentage = (correctAnswers / totalQuestions) * 100

print("\n" + "=" * 30)
print("СТАТИСТИКА:")
print("=" * 30)
print(f"Общее время: {totalTime:.1f} секунд")
print(f"Среднее время на вопрос: {avgTime:.1f} сек")
print(f"Правильных ответов: {correctAnswers}/{totalQuestions}")
print(f"Процент правильных: {percentage:.1f}%")