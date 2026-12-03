valid_rows = []
sold = {}
kinds = {}

try:
    with open("snacks.txt", "r", encoding="utf-8") as file:
        for line in file:
            fields = line.strip().split(",")

            if len(fields) != 3:
                continue

            name = fields[0].strip()
            snack = fields[1].strip()

            try:
                amount = int(fields[2].strip())
            except ValueError:
                continue

            row = (name, snack, amount)
            valid_rows.append(row)

            sold[name] = amount

            if snack not in kinds:
                kinds[snack] = []

            kinds[snack].append(name)

except FileNotFoundError:
    print("File not found.")

else:
    print(len(valid_rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds.get("chips", [])))

    with open("big.txt", "w", encoding="utf-8") as file:
        for name, snack, amount in valid_rows:
            if amount >= 3:
                file.write(name + "\n")
