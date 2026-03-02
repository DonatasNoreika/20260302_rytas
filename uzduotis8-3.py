import datetime

while True:
    try:
        metai = int(input("Metai: "))
        menuo = int(input("Mėnuo: "))
        diena = int(input("Diena: "))
        data = datetime.datetime(metai, menuo, diena)
        break
    except ValueError as err:
        print("Neteisingai įvesta data:", err)


delta = datetime.datetime.today() - data
print(f"Nuo {data} praėjo:")
print("Metų:", round(delta.days // 365.25))
print("Dienų:", delta.days)