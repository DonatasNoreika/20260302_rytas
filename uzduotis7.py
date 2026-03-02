
with open("failas.txt", 'w', encoding="UTF-8") as file:
    for x in range(3):
        eilute = input("Įveskite norimą tekstą: ")
        file.write(eilute + "\n")

with open("failas.txt", 'r', encoding="UTF-8") as file:
    for eilute in file:
        print(len(eilute.strip()), eilute)


