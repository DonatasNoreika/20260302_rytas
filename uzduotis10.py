import pickle

try:
    with open("pastabos.pkl", 'rb') as file:
        pastabos = pickle.load(file)
except FileNotFoundError:
    pastabos = []

while True:
    veiksmas = int(input("1 - peržiūrėti, 2 - įvesti, 0 - išeiti: "))
    match veiksmas:
        case 1:
            print(pastabos)
        case 2:
            pastaba = input("Įveskite pastabą: ")
            pastabos.append(pastaba)
            with open("pastabos.pkl", 'wb') as file:
                pickle.dump(pastabos, file)
        case 0:
            print("Viso gero")
            break
        case _:
            print("Neteisingas pasirinkimas")
