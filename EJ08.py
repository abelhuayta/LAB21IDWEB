import json

equipos = [
    {"Nombre": "Alianza Lima", "país": "Perú", "nivelAtaque": 78, "nivelDefensa": 72},
    {"Nombre": "Universitario", "país": "Perú", "nivelAtaque": 75, "nivelDefensa": 74},
    {"Nombre": "Boca Juniors", "país": "Argentina", "nivelAtaque": 80, "nivelDefensa": 77},
]

cadena_json = json.dumps(equipos, ensure_ascii=False, indent=4)
print(cadena_json)
