import json

ARCHIVO_NOTAS = "notas.json"

def cargar_notas() -> dict:
    """Carga el diccionario desde notas.json, o crea uno inicial si no existe."""
    try:
        with open(ARCHIVO_NOTAS, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        notas_iniciales = {
            "algebra": {"estado": "Aprobada", "notas": [8, 7, 9]},
            "ayed": {"estado": "Aprobada", "notas": [10, 8, 9]},
            "analisis": {"estado": "regularizada", "notas": None},
        }
        guardar_notas(notas_iniciales)
        return notas_iniciales

def guardar_notas(datos: dict) -> None:
    """Guarda el diccionario actualizado en notas.json."""
    with open(ARCHIVO_NOTAS, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

notas = cargar_notas()

# 1. Creamos nuestra "base de datos" local y la función que Gemini podrá usar
def obtener_nota_materia(materia: str) -> str:
    """Devuelve la nota y estado de una materia cursada por el usuario."""
    clave = materia.lower().strip()
    if clave not in notas: 
        return f"No encontre la materia '{materia}' en tus registro."

    info = notas[clave]
    return f"Estado: {info['estado']}, Notas: {info['notas']}"

def calcular_promedio() -> str:
    """devuelve el promedio des todas las notas de las materias"""
    sumar_notas = []

    for materia in notas:
        lista_notas = notas[materia]["notas"]
        if lista_notas is not None:
           sumar_notas.extend(lista_notas)
    if not sumar_notas:
        return "No hay notas cargadas para calcular el promedio. "

      
    promedio = sum(sumar_notas) / len(sumar_notas)
    return f"Tu promedio es {promedio:.2f}."
        
def listar_materias() -> str:
    """Devuelve la lista completa de materias registradas con su estado y notas."""
    if not notas:
        return "No hay materias registradas todavía."

    lineas = []
    for nombre, info in notas.items():
        notas_txt = info["notas"] if info["notas"] is not None else "Sin notas"
        lineas.append(f"- {nombre}: {info['estado']} ({notas_txt})")

    return "\n".join(lineas)

def agregar_materia(materia: str, nota: int) -> str:
    """agrega una materia con su nota respectiva a el array notas"""
    if not  (1 <= nota <= 10):
        return f"La nota {nota} no es valida. Debe estar entre 1 y 10"
    clave = materia.lower().strip()
    notas[clave] = {"estado": "Desaprobado",
                    "notas": [nota]}
    
    if nota >= 4:
        notas[clave]["estado"] = "Aprobado"
    
    guardar_notas(notas)

    return f"la materia {materia} se agrego correctamente"

def agregar_nota_a_materia(materia: str, nota: int) -> str:
    """Agrega una nueva nota a una materia que ya existe en el registro."""
    if not  (1 <= nota <= 10):
        return f"La nota {nota} no es valida. Debe estar entre 1 y 10"
    clave = materia.lower().strip()
    if clave not in notas:
        return f"No encontré la materia '{materia}' en tus registros."

    if notas[clave]["notas"] is None:
        notas[clave]["notas"] = [nota]
    else:
        notas[clave]["notas"].append(nota)

    notas[clave]["estado"] = "Aprobado" if nota >= 4 else "Desaprobado"
    guardar_notas(notas)
    return f"Se agregó la nota {nota} a '{materia}'. Notas actuales: {notas[clave]['notas']}."


def eliminar_materia(materia: str) -> str:
    """Elimina una materia del registro."""
    clave = materia.lower().strip()
    if clave not in notas:
        return f"No encontré la materia '{materia}' para eliminar."

    del notas[clave]
    guardar_notas(notas)
    return f"La materia '{materia}' fue eliminada correctamente."
