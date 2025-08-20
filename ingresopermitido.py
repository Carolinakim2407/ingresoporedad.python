edad = int(input("Por favor, ingrese la edad : \n"))

permitido = True if edad >= 18 else False

print("¡Puedes entrar a la discoteca!") if permitido else print("lo sentimos, no puedes ingresar siendo menor de edad")

