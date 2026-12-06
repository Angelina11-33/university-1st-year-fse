def drawRectangle(rows, columns, ch='#'):
    print(f"\nПРЯМОУГОЛЬНИК {rows}x{columns}:")
    for rowIndex in range(rows):
        for colIndex in range(columns):
            print(ch, end='')
        print()


def drawRightTriangle(rows, ch='#'):
    print("\nПРАВЫЙ ТРЕУГОЛЬНИК:")
    for rowCount in range(1, rows + 1):
        for colIndex in range(rowCount):
            print(ch, end='')
        print()


def drawFrame(rows, columns, ch='#'):
    print(f"\nРАМКА {rows}*{columns}:")
    for rowIndex in range(rows):
        for colIndex in range(columns):
            if rowIndex == 0 or rowIndex == rows - 1 or colIndex == 0 or colIndex == columns - 1:
                print(ch, end='')
            else:
                print(' ', end='')
        print()


totalRows = int(input("Введите количество строк (n): "))
totalColumns = int(input("Введите количество столбцов (m): "))

drawRectangle(totalRows, totalColumns)
drawRightTriangle(totalRows)
drawFrame(totalRows, totalColumns)