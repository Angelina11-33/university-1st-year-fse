from pathlib import Path


def decodeRle(seq):
    chars = list()
    i = 0
    while i < len(seq):
        if seq[i].isdigit():
            count = int(seq[i])
            letter = seq[i + 1]
            for _ in range(count):
                chars.append(letter)
            i = i + 2
        else:
            chars.append(seq[i])
            i = i + 1
    return "".join(chars)


def readSequences(filename):
    records = list()
    fhand = open(filename, encoding="utf-8")
    for line in fhand:
        line = line.strip()
        if line == "":
            continue
        parts = line.split("\t")
        if len(parts) < 3:
            continue
        protein = parts[0].strip()
        organism = parts[1].strip()
        chain = decodeRle("".join(parts[2:]).strip())
        records.append([protein, organism, chain])
    fhand.close()
    return records


def readCommands(filename):
    commands = list()
    fhand = open(filename, encoding="utf-8")
    for line in fhand:
        line = line.strip()
        if line != "":
            commands.append(line)
    fhand.close()
    return commands


def findProtein(records, targetName):
    for item in records:
        if item[0] == targetName:
            return item
    return None


def aminoDiff(seq1, seq2):
    minLen = min(len(seq1), len(seq2))
    diff = 0
    for i in range(minLen):
        if seq1[i] != seq2[i]:
            diff = diff + 1
    diff = diff + abs(len(seq1) - len(seq2))
    return diff


def aminoMode(seq):
    alphabet = [
        "A", "C", "D", "E", "F", "G", "H", "I", "K", "L",
        "M", "N", "P", "Q", "R", "S", "T", "V", "W", "Y",
    ]
    maxCount = 0
    for ch in alphabet:
        cnt = seq.count(ch)
        if cnt > maxCount:
            maxCount = cnt

    bestLetters = list()
    for ch in alphabet:
        if seq.count(ch) == maxCount:
            bestLetters.append(ch)
    bestLetters.sort()
    return bestLetters[0], maxCount


def processFiles(seqFile, cmdFile, outFile, author="Angelina Ploskikh"):
    records = readSequences(seqFile)
    commands = readCommands(cmdFile)

    out = list()
    out.append(author)
    out.append("Genetic Searching")
    out.append("-" * 74)

    index = 1
    for cmd in commands:
        code = f"{index:03d}"
        parts = cmd.split("\t")
        op = parts[0].strip()

        if op == "search":
            query = decodeRle(parts[1].strip()) if len(parts) > 1 else ""
            out.append(f"{code}   search   {query}")
            out.append("organism\t\t\t\tprotein")

            found = list()
            for rec in records:
                if query in rec[2]:
                    found.append(rec)

            if len(found) > 0:
                for rec in found:
                    out.append(f"{rec[1]}\t\t{rec[0]}")
            else:
                out.append("NOT FOUND")

        elif op == "diff":
            p1 = parts[1].strip() if len(parts) > 1 else ""
            p2 = parts[2].strip() if len(parts) > 2 else ""
            out.append(f"{code}   diff   {p1}   {p2}")
            out.append("amino-acids difference:")

            r1 = findProtein(records, p1)
            r2 = findProtein(records, p2)
            missing = list()
            if r1 is None:
                missing.append(p1)
            if r2 is None:
                missing.append(p2)

            if len(missing) > 0:
                out.append("MISSING: " + ", ".join(missing))
            else:
                out.append(str(aminoDiff(r1[2], r2[2])))

        elif op == "mode":
            p = parts[1].strip() if len(parts) > 1 else ""
            out.append(f"{code}   mode   {p}")
            out.append("amino-acid occurs:")

            r = findProtein(records, p)
            if r is None:
                out.append(f"MISSING: {p}")
            else:
                ch, cnt = aminoMode(r[2])
                out.append(f"{ch}          {cnt}")

        out.append("-" * 74)
        index = index + 1

    fout = open(outFile, "w", encoding="utf-8")
    for line in out:
        fout.write(line + "\n")
    fout.close()


baseDir = Path(__file__).resolve().parent if "__file__" in globals() else Path(".")

for num in ("0", "1", "2"):
    processFiles(
        str(baseDir / f"sequences.{num}.txt"),
        str(baseDir / f"commands.{num}.txt"),
        str(baseDir / f"genedata.{num}.txt"),
    )
