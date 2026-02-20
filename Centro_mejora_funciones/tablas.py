from datos import pedir_datos
from notas import obtener_notas
from resumen import resumen_final

def obtener_tabla():

    tabla = []

    while True:
        nombre, edad = pedir_datos()
        n1, n2, n3, media, asistencia, promociona = obtener_notas()

        resumen_final(nombre, edad, media, asistencia, promociona)

        estudiante = {
            "Nombre": nombre,
            "Edad": edad,
            "Media": round(media,2),
            "Asistencia": asistencia,
            "Promociona": "Sí" if promociona else "No"
        }

        tabla.append(estudiante)

        continuar = input("¿Agregar otro estudiante? (si/no): ").lower()
        if continuar != "si":
            break

    print("\n========= TABLA FINAL =========")
    print(f"{'Nombre':<20}{'Edad':<6}{'Media':<8}{'Asist.':<10}{'Promo'}")
    print("-"*55)

    for e in tabla:
        print(f"{e['Nombre']:<20}{e['Edad']:<6}{e['Media']:<8}{e['Asistencia']:<10}{e['Promociona']}")