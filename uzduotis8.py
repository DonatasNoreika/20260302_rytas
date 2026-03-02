import datetime

data_str = input("Įveskite gimimo datą (YYYY-MM-DD): ")
data = datetime.datetime.strptime(data_str, "%Y-%m-%d")
delta = datetime.datetime.today() - data
print(f"Nuo {data} praėjo:")
print("Metų:", round(delta.days // 365.25))
print("Dienų:", delta.days)