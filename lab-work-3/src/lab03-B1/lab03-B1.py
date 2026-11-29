def wrapCoord(pos, delta, limit):
    return ((pos - 1 + delta) % limit) + 1


def formatPos(pos):
    if pos is None:
        return "( ?, ?)"
    return f"({pos[0]:2d},{pos[1]:2d})"


for idx in range(1, 6):
    inputFile = f"{idx}.ChaseData.txt"
    outputFile = f"{idx}.PursuitLog.txt"

    with open(inputFile, "r", encoding="utf-8") as file:
        lines = [line.strip() for line in file if line.strip()]

    rows, cols = map(int, lines[0].split())

    catPos = None
    mousePos = None
    catDist = 0
    mouseDist = 0
    caught = False
    records = []

    for line in lines[1:]:
        parts = line.split()
        cmd = parts[0]

        if cmd == "M":
            r = int(parts[1])
            c = int(parts[2])
            if mousePos is None:
                mousePos = (r, c)
            else:
                mouseDist += abs(r) + abs(c)
                newR = wrapCoord(mousePos[0], r, rows)
                newC = wrapCoord(mousePos[1], c, cols)
                mousePos = (newR, newC)
            if catPos is not None and mousePos == catPos:
                caught = True

        elif cmd == "C":
            r = int(parts[1])
            c = int(parts[2])
            if catPos is None:
                catPos = (r, c)
            else:
                catDist += abs(r) + abs(c)
                newR = wrapCoord(catPos[0], r, rows)
                newC = wrapCoord(catPos[1], c, cols)
                catPos = (newR, newC)
            if catPos is not None and mousePos == catPos:
                caught = True

        elif cmd == "P":
            if catPos is not None and mousePos is not None:
                distBetween = abs(catPos[0] - mousePos[0]) + abs(catPos[1] - mousePos[1])
            else:
                distBetween = None
            records.append((catPos, mousePos, distBetween))

    outputLines = [
        "Cat and Mouse",
        "",
        "   Cat       Mouse     Distance",
        "-" * 35,
    ]

    for catItem, mouseItem, distItem in records:
        catStr = formatPos(catItem)
        mouseStr = formatPos(mouseItem)
        if distItem is not None:
            outputLines.append(f"{catStr:<11} {mouseStr:<11} {distItem:>4}")
        else:
            outputLines.append(f"{catStr:<11} {mouseStr:<11}")

    outputLines.append("-" * 35)
    outputLines.append("")
    outputLines.append("Distance   Mouse    Cat")
    outputLines.append(f"           {mouseDist:>3}      {catDist:>3}")
    outputLines.append("")

    if caught:
        outputLines.append("Cat caught Mouse")
    else:
        outputLines.append("Mouse evaded Cat")

    outputText = "\n".join(outputLines) + "\n"

    with open(outputFile, "w", encoding="utf-8") as file:
        file.write(outputText)

    print(f"=== Файл {outputFile} ===")
    print(f"{outputText}")