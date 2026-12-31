# 1. IMPORTACIONES: Traemos herramientas integradas de Python
import json  # Permite leer y traducir archivos .json a diccionarios de Python
import sys   # Permite comunicarnos con la terminal (ej. avisar si hubo un error)

# 2. CONSTANTE DE CONFIGURACIÓN: Lista fija con las llaves que TODO ejercicio debe tener.
# Se escribe en MAYÚSCULAS por convención para indicar que no debe cambiar.
REQUIRED_FIELDS = [
    "id", "level", "skill", "topic", "mechanics",
    "prompt", "options", "answer", "rationale"
]

# 3. FUNCIÓN PRINCIPAL: Agrupa toda la lógica de inspección para poder reutilizarla
def validate_item(file_path):
    # Abrimos el archivo JSON en modo lectura ("r") respetando tildes y eñes (utf-8).
    # El bloque 'with' asegura que el archivo se cierre solo al terminar de leerlo.
    with open(file_path, "r", encoding="utf-8") as f:
        item = json.load(f)  # Convierte el texto JSON en un diccionario de Python

    # Creamos una lista vacía donde iremos guardando cualquier error que encontremos
    errors = []

    # --- REGLA 1: Campos obligatorios presentes y no vacíos ---
    # Recorremos uno por uno los nombres de nuestra lista REQUIRED_FIELDS
    for field in REQUIRED_FIELDS:
        # Si la llave NO existe en el JSON, o si existe pero está vacía ("", [], None)
        if field not in item or not item[field]:
            errors.append(f"Falta o está vacío el campo obligatorio: '{field}'")

    # --- REGLA 2: Opciones válidas (mínimo 2 y sin duplicados) ---
    # .get("options", []) busca las opciones; si no existen, devuelve una lista vacía sin romper el script
    options = item.get("options", [])
    
    # Verificamos que 'options' realmente sea una lista y tenga al menos 2 elementos
    if not isinstance(options, list) or len(options) < 2:
        errors.append("'options' debe ser una lista con al menos 2 elementos.")
    # set(options) elimina duplicados automáticamente. Si el tamaño cambia, había opciones repetidas
    elif len(options) != len(set(options)):
        errors.append("'options' contiene opciones duplicadas.")

    # --- REGLA 3: Integridad de la respuesta ---
    answer = item.get("answer")
    # Comprobamos que la respuesta correcta exista textualmente dentro de la lista de opciones
    if isinstance(options, list) and answer not in options:
        errors.append(f"La respuesta '{answer}' no está dentro de 'options': {options}")

    # --- RESULTADO FINAL ---
    if errors:  # Si la lista 'errors' tiene al menos un elemento, la validación falló
        print("❌ Validación FALLIDA:")
        for err in errors:
            print(f"  - {err}")
        # sys.exit(1) le avisa a la terminal (y a GitHub en el futuro) que el proceso terminó con ERROR
        sys.exit(1)
    else:  # Si la lista 'errors' está vacía, todo está en orden
        print(f"✅ Ítem '{item['id']}' validado correctamente.")

# 4. PUNTO DE ENTRADA: Esta condición asegura que el código solo se ejecute
# cuando corremos este archivo directamente desde la terminal.
if __name__ == "__main__":
    validate_item("data/sample_item.json")