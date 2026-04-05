# Aplicación de Lista de Tareas (Semana 16) - GUI con Atajos de Teclado

## Descripción del Proyecto
Esta aplicación es una evolución del sistema de gestión de tareas desarrollado en la Semana 15. Permite a los usuarios administrar sus tareas diarias de manera eficiente mediante una interfaz gráfica de usuario (GUI) construida con **Tkinter**, integrando ahora **atajos de teclado** para optimizar la experiencia de uso.

El proyecto sigue estrictamente una **arquitectura modular por capas**, garantizando la separación de responsabilidades entre la lógica de negocio, los modelos de datos y la interfaz de usuario.

## Características Principales
* **Gestión de Tareas:** Añadir, listar, marcar como completadas y eliminar tareas.
* **Arquitectura Robusta:** Separación clara en capas (Modelos, Servicios, UI).
* **Interacción Avanzada:** Soporte completo para teclado mediante eventos `.bind()`.
* **Feedback Visual:** Diferenciación visual clara entre tareas pendientes y completadas (cambio de color en la lista).

## Estructura del Proyecto
```text
lista_tareas_app/
│
├── main.py                 # Punto de entrada del sistema
├── modelos/
│   ├── __init__.py
│   └── tarea.py            # Definición de la clase Tarea
├── servicios/
│   ├── __init__.py
│   └── tarea_servicio.py   # Lógica de negocio y gestión de datos
└── ui/
    ├── __init__.py
    └── app_tkinter.py      # Interfaz gráfica y manejo de eventos