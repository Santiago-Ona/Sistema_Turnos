# Requerimiento 1: Sistema de Turnos Médicos
# Paciente se representa como una tupla: (nombre, edad, especialidad)
consultorio_cola = []

def agregar_paciente(nombre, edad, especialidad):
    """Agrega un paciente al final de la cola."""
    paciente = (nombre, edad, especialidad)
    consultorio_cola.append(paciente)
    print(f"Paciente {nombre} agregado. Turno: {len(consultorio_cola)}")

def atender_paciente():
    """Atiende y elimina al primer paciente de la cola (FIFO)."""
    if consultorio_cola:
        # .pop(0) elimina y retorna el elemento en la posición 0 (el primero)
        paciente_atendido = consultorio_cola.pop(0) 
        nombre, edad, especialidad = paciente_atendido
        print(f"ATENDIDO: {nombre}, {edad} años, para {especialidad}")
        return paciente_atendido
    else:
        print("No hay pacientes en espera.")
        return None

def mostrar_espera():
    """Muestra la lista de pacientes esperando."""
    print("\n--- Pacientes en Espera (Cola) ---")
    if consultorio_cola:
        for i, (nombre, _, especialidad) in enumerate(consultorio_cola):
            print(f"[{i+1}] {nombre} ({especialidad})")
    else:
        print("La cola de espera está vacía.")
    print("------------------------------------\n")

# --- Demostración y Ejecución (para la captura) ---
print("### 1. Sistema de Turnos Médicos ###")
agregar_paciente("SANTIAGO OÑA", 35, "Neurología")
agregar_paciente("JUAN CARLOS MACIAS", 50, "Cardiología")
agregar_paciente("VANESSA NOBOA", 22, "Oftalmología")
mostrar_espera()
atender_paciente() # Atiende a SANTIAGO OÑA
mostrar_espera()
agregar_paciente("MARTA GONZALEZ", 40, "Mediciana General")
mostrar_espera()