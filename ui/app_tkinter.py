import tkinter as tk
from tkinter import ttk, messagebox


class TodoApp:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio
        self.root.title("Lista de Tareas - Semana 16 (Shortcuts)")
        self.root.geometry("550x500")

        # --- Interfaz ---
        tk.Label(root, text="Escribe una tarea y presiona Enter:", font=("Arial", 10)).pack(pady=5)

        self.entry_tarea = tk.Entry(root, width=40, font=("Arial", 10))
        self.entry_tarea.pack(pady=5)
        self.entry_tarea.focus_set()

        # Botones
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Añadir (Enter)", command=self.añadir_tarea).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Completar (C)", command=self.completar_tarea).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Eliminar (Del)", command=self.eliminar_tarea).pack(side=tk.LEFT, padx=5)

        # Treeview con colores (Tags)
        self.tree = ttk.Treeview(root, columns=("ID", "Tarea", "Estado"), show='headings', height=10)
        self.tree.heading("ID", text="ID")
        self.tree.heading("Tarea", text="Descripción")
        self.tree.heading("Estado", text="Estado")

        self.tree.column("ID", width=40, anchor="center")
        self.tree.column("Tarea", width=300)
        self.tree.column("Estado", width=100, anchor="center")
        self.tree.pack(pady=10, padx=10)

        # Colores para el feedback visual
        self.tree.tag_configure('completada', background='#d4edda', foreground='#155724')  # Verde suave

        # --- CONFIGURACIÓN DE ATAJOS (BINDING) ---
        # Enter para añadir (en el entry)
        self.entry_tarea.bind('<Return>', lambda event: self.añadir_tarea())

        # Atajos globales en la ventana principal
        self.root.bind('<KeyPress-c>', lambda event: self.completar_tarea())
        self.root.bind('<KeyPress-C>', lambda event: self.completar_tarea())
        self.root.bind('<Delete>', lambda event: self.eliminar_tarea())
        self.root.bind('<KeyPress-d>', lambda event: self.eliminar_tarea())
        self.root.bind('<Escape>', lambda event: self.root.destroy())

    def añadir_tarea(self):
        desc = self.entry_tarea.get()
        if self.servicio.agregar_tarea(desc):
            self.entry_tarea.delete(0, tk.END)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Atención", "Escribe una descripción.")

    def completar_tarea(self):
        selected = self.tree.selection()
        if selected:
            tarea_id = self.tree.item(selected)['values'][0]
            self.servicio.marcar_completada(tarea_id)
            self.actualizar_lista()

    def eliminar_tarea(self):
        selected = self.tree.selection()
        if selected:
            tarea_id = self.tree.item(selected)['values'][0]
            self.servicio.eliminar_tarea(tarea_id)
            self.actualizar_lista()

    def actualizar_lista(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        for tarea in self.servicio.obtener_todas():
            estado = "✔ Hecho" if tarea.completada else "Pendiente"
            tag = 'completada' if tarea.completada else ''
            self.tree.insert("", tk.END, values=(tarea.id, tarea.descripcion, estado), tags=(tag,))