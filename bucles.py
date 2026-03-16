sensores = [65, 90, 72, 85, 60]
limite = 80
contador = 0
while contador < 5:
    temperatura = sensores[contador]
    if temperatura > limite:
        print(f"Alerta: Temperatura {temperatura} supera el límite de {limite}")
    else:
        print("Snsor", contador + 1, "temperatura normal:", temperatura)
    contador = contador + 1

    print("revision de sensores completada con exito")
