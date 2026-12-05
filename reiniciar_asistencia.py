"""Deja la asistencia en cero: borra clases y registros; conserva usuarios, materias e inscripciones.

Uso:   py reiniciar_asistencia.py
"""
import basedatos

basedatos.crear_tablas()
if input("Se borrarán todas las clases y asistencias. Escribe SI para confirmar: ").strip() == "SI":
    con = basedatos.conectar()
    tablas = ["asistencias", "sesiones"]
    for i in range(len(tablas)):
        con.execute("DELETE FROM " + tablas[i])
    con.commit()
    con.close()
    print("Listo: la asistencia quedó en cero.")
else:
    print("No se borró nada.")
