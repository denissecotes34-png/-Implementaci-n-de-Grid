"""Catálogo de datos del formulario: carreras, asignaturas y servicios."""

# Asignaturas disponibles según la carrera elegida
ASIGNATURAS = {
    "Ingeniería en Software": ["Programación I", "Estructuras de Datos", "Bases de Datos",
                               "Ingeniería de Requisitos", "Desarrollo Web"],
    "Administración de Empresas": ["Contabilidad I", "Microeconomía", "Mercadeo",
                                   "Gestión de Proyectos", "Finanzas"],
    "Derecho": ["Derecho Civil", "Derecho Penal", "Derecho Constitucional",
                "Introducción al Derecho", "Ética Jurídica"],
    "Psicología": ["Psicología General", "Neurociencia", "Psicología Social",
                   "Estadística", "Desarrollo Humano"],
}
COSTO_ASIGNATURA = 3500
SERVICIOS = {"Laboratorio": 1500, "Biblioteca digital": 800, "Transporte": 2500}
MAX_ASIGNATURAS = 4
