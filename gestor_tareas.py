class GestorTareas:
    def __init__(self):
        self.tareas = []

    def agregar_tarea(self, descripcion):
        self.tareas.append({"descripcion": descripcion, "hecha": False})

    def listar_tareas(self):
        for i, tarea in enumerate(self.tareas, 1):
            estado = "✅" if tarea["hecha"] else "❌"
            print(f"{i}. {tarea['descripcion']} [{estado}]")

    def marcar_hecha(self, indice):
        if 0 < indice <= len(self.tareas):
            self.tareas[indice -1]["hecha"] = True

if __name__ == "__main__":
    gestor = GestorTareas()

    gestor.agregar_tarea("Aprender Frances")
    gestor.agregar_tarea("Practicar Python")
    gestor.listar_tareas()
    gestor.marcar_hecha(1)
    gestor.listar_tareas()
