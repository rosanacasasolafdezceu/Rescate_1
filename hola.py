from collections import namedtuple, deque

# hola.py


# Definición de tareas y dependencias
Task = namedtuple('Task', ['id', 'name', 'duration', 'dependencies'])

tasks = [
    Task('A', 'Identificar servidores afectados', 15, []),
    Task('B', 'Priorizar datos críticos', 20, ['A']),
    Task('C', 'Activar protocolo de recuperación', 10, ['A']),
    Task('D', 'Asignar técnicos a servidores', 5, ['B', 'C']),
    Task('E', 'Recuperar datos de servidor 1', 30, ['D']),
    Task('F', 'Recuperar datos de servidor 2', 25, ['E']),
    Task('G', 'Validar integridad de datos recuperados', 15, ['F']),
    Task('H', 'Generar informe preliminar para dirección', 10, ['G']),
    Task('I', 'Comunicar a clientes afectados', 20, ['G']),
    Task('J', 'Coordinar con equipo legal', 15, ['G']),
    Task('K', 'Preparar plan de contingencia', 25, ['G']),
]

# Objetivo del Proyecto
objetivo = (
    "Rescatar los datos médicos más críticos en 120 minutos, "
    "siguiendo el orden lógico de tareas, optimizando el uso de técnicos, "
    "y comunicando eficazmente a todos los stakeholders."
)

# Diagrama de flujo (texto)
def diagrama_flujo(tasks):
    print("Diagrama de Flujo del Cronograma:")
    for t in tasks:
        deps = ', '.join(t.dependencies) if t.dependencies else 'Ninguna'
        print(f"Tarea {t.id}: {t.name} ({t.duration} min) - Depende de: {deps}")

# Nivelación de recursos
def nivelacion_recursos(tasks, tecnicos=3):
    tiempo = 0
    en_progreso = []
    completadas = set()
    cola = deque(tasks)
    plan = []

    while cola or en_progreso:
        # Añadir tareas que pueden empezar
        for t in list(cola):
            if all(dep in completadas for dep in t.dependencies):
                if t.id in ['E', 'F']:  # Solo un servidor a la vez
                    if any(x.id in ['E', 'F'] for x in en_progreso):
                        continue
                if len(en_progreso) < tecnicos:
                    en_progreso.append({'task': t, 'fin': tiempo + t.duration})
                    plan.append((tiempo, t.id, t.name))
                    cola.remove(t)
        # Avanzar tiempo al siguiente fin de tarea
        if en_progreso:
            next_fin = min(x['fin'] for x in en_progreso)
            tiempo = next_fin
            for x in list(en_progreso):
                if x['fin'] == tiempo:
                    completadas.add(x['task'].id)
                    en_progreso.remove(x)
        else:
            break
    return plan, tiempo

# Plan de comunicación de crisis
def plan_comunicacion():
    return [
        "1. Informar a la dirección tras validar datos (tarea H).",
        "2. Comunicar a clientes afectados tras validación (tarea I).",
        "3. Coordinar con equipo legal tras validación (tarea J).",
        "4. Preparar plan de contingencia para stakeholders internos (tarea K)."
    ]

if __name__ == "__main__":
    print("Objetivo del Proyecto:")
    print(objetivo)
    print("\n---")
    diagrama_flujo(tasks)
    print("\n---")
    plan, total = nivelacion_recursos(tasks)
    print("Nivelación de Recursos (Plan de ejecución):")
    for inicio, tid, nombre in plan:
        print(f"Min {inicio}: Iniciar {tid} - {nombre}")
    print(f"Tiempo total estimado: {total} minutos")
    print("\n---")
    print("Plan de Comunicación de Crisis:")
    for paso in plan_comunicacion():
        print(paso)