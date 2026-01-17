temp = float(input("Temperatura: "))
origem = input("De (C, F, K): ").upper()
destino = input("Para (C, F, K): ").upper()

# Primeiro, converte a origem para Celsius (base comum)
if origem == "F":
    celsius = (temp - 32) * 5/9
elif origem == "K":
    celsius = temp - 273.15
else:
    celsius = temp

# Agora, converte de Celsius para o destino
if destino == "F":
    resultado = (celsius * 9/5) + 32
elif destino == "K":
    resultado = celsius + 273.15
else:
    resultado = celsius

print(f"Resultado: {resultado:.2f} {destino}")