def revisar_sensores(numero, temperatura, limite):
    if temperatura > limite:
        print(f"Alerta: Temperatura {temperatura} supera el límite de {limite}")
    else:
        print("Sensor", numero, "correcto - temperatura:", temperatura)

        sensores= [65, 90, 72, 85, 60]
        limite = 80
        contador = 0

        while contador < 5:
            revisar_sensores(contador + 1, sensores[contador], limite)
            contador = contador + 1

        print("Revisión de sensores completada con éxito")
        