# zmones = {}
#
# for x in range(3):
#     vardas = input("Vardas: ")
#     amzius = int(input("Amžius: "))
#     zmones[vardas] = amzius
#
# print(zmones)

zmones = {'Toma': 12, 'Roka': 18, 'Lauras': 14}

# for zmogus in zmones.keys():
#     print(zmogus)
#
# for zmogus in zmones.values():
#     print(zmogus)

print("Vyriausias amžius:", max(zmones.values()))
print("Vyriausias žmogus:", max(zmones, key=zmones.get))