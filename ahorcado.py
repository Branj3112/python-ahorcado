import random

palabras = ["python", "programacion", "ahorcado", "desarrollo", "juego"]

palabra_secreta = random.choice(palabras)
letras_adivinadas = []
intentos = 5
palabra_adivinada = False
print("¡Bienvenido al juego del Ahorcado!")
print("La palabra secreta tiene", len(palabra_secreta), "letras.")
print()
while intentos > 0 and not palabra_adivinada:
    letra = input("Ingresa una letra: ").lower()

    if letra in letras_adivinadas:
        print("Ya has adivinado esa letra. Intenta con otra.")
        continue

    letras_adivinadas.append(letra)

    if letra in palabra_secreta:
        print("¡Correcto!")
    else:
        intentos -= 1
        print("¡Incorrecto! Te quedan", intentos, "intentos.")

    palabra_mostrada = ""
    for letra_secreta in palabra_secreta:
        if letra_secreta in letras_adivinadas:
            palabra_mostrada += letra_secreta + " "
        else:
            palabra_mostrada += "_ "

    print(palabra_mostrada.strip())

    if "_" not in palabra_mostrada:
        palabra_adivinada = True
if palabra_adivinada:
    print("¡Felicidades! Has adivinado la palabra secreta:", palabra_secreta)
else:
    print("¡Has perdido! La palabra secreta era:", palabra_secreta)                         
