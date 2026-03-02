import pendulum

while True:
    try:
        metai = int(input("Metai: "))
        menuo = int(input("Mėnuo: "))
        diena = int(input("Diena: "))
        valandos = int(input("Valandos: "))
        minutes = int(input("Minutės: "))
        sekundes = int(input("Sekundės: "))
        data = pendulum.datetime(metai, menuo, diena, valandos, minutes, sekundes)
        break
    except ValueError as err:
        print("Neteisingai įvesta data:", err)


delta = data.diff(pendulum.today())
print(f"Nuo {data} praėjo:")
print("Metų:", delta.in_years())
print("Mėnesių:", delta.in_months())
print("Savaičių:", delta.in_weeks())
print("Dienų:", delta.in_days())
print("Valandų:", delta.in_hours())
print("Minučių:", delta.in_minutes())
print("Sekundžių:", delta.in_seconds())
