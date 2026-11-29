previous = int(input("Введите предыдущее показание: "))
current = int(input("Введите текущее показание: "))

if current >= previous:
    used = current - previous
else:
    used = (10000 - previous) + current

if used <= 300:
    amount = 21.0
elif used <= 600:
    amount = 21.0 + (used - 300) * 0.06
elif used <= 800:
    amount = 21.0 + 300 * 0.06 + (used - 600) * 0.04
else:
    amount = 21.0 + 300 * 0.06 + 200 * 0.04 + (used - 800) * 0.025

if used > 0:
    avgPrice = amount / used
else:
    avgPrice = 0.0

amountRounded = round(amount, 2)
avgPriceRounded = round(avgPrice, 2)

print(f"{'Предыдущее':>12} {'Текущее':>10} {'Использовано':>14} {'К оплате':>10} {'Ср. цена m^3':>14}")
print(f"{previous:>12} {current:>10} {used:>14} {amount:>10.2f} {avgPrice:>14.2f}")