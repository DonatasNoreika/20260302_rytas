import datetime

while True:
    try:
        data_str = input("Įveskite gimimo datą (YYYY-MM-DD): ")
        data = datetime.datetime.strptime(data_str, "%Y-%m-%d")
        break
    except ValueError as err:
        print("Neteisingai įvesta data:", err)


delta = datetime.datetime.today() - data
print(f"Nuo {data} praėjo:")
print("Metų:", round(delta.days // 365.25))
print("Dienų:", delta.days)