instalacion = {
    "nombre": "Planta Madrid",
    "temperatura": 90,
    "presión": 45,
    "estado": "activo"
}

print(instalacion["nombre"])
print(instalacion["temperatura"])
print(instalacion["estado"])
if instalacion["temperatura"] > 80:
    print("ALERTA en " + instalacion["nombre"])

instalaciones = [
    {
        "nombre": "Planta Madrid", "temperatura": 90, "estado": "activa"},
    {
        "nombre": "Planta Barcelona", "temperatura": 65, "estado": "activa"},
    {
        "nombre": "Planta Valencia", "temperatura": 85, "estado": "inactiva"}
]

for planta in instalaciones:
    if planta["temperatura"] > 80:
        print("ALERTA en", planta["nombre"], "- Temperatura: ", planta["temperatura"])
    else:
        print("OK -", planta["nombre"], "- Temperatura: ", planta["temperatura"])

      
      

