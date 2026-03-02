import random

spejamas = random.randint(1, 20)

while True:
    spejimas = int(input('Spėkite skaičių: '))
    if spejimas > spejamas:
        print("Mažiau")
    if spejimas < spejamas:
        print("Daugiau")
    if spejimas == spejamas:
        print(f"Atspėjote, spėjamas skaičius: {spejamas}")
        break