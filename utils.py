import re
import unicodedata
import tkinter as tk
from tkinter import PhotoImage
import os
import sys
import time

from columns import Column

def create_registry(current_pacient, row, medication_normalized):
    """Create a new medication registry from a row."""
    other_fields = [
        Column.ACCION.display_name,
        Column.DESDE_HASTA.display_name,
        Column.VIA.display_name,
        Column.ADE.display_name,
        Column.DE.display_name,
        Column.CO.display_name,
        Column.ME.display_name,
        Column.CE.display_name,
        Column.NO.display_name,
        Column.OTROS.display_name,
        ]
    registry = {
        Column.PACIENTE.display_name: current_pacient,
        Column.MEDICACION.display_name: medication_normalized.replace('\n', ' '),
        Column.DETALLE_DOSIS.display_name: None,
    }
    registry.update({field: row.get(field, '') for field in other_fields})
    return registry

def append_dose_description(registry, cell_text):
    """Append dose description to registry if not already set."""
    description = cell_text.replace('\n', ' ').strip()
    if registry[Column.DETALLE_DOSIS.display_name] is None:
        registry[Column.DETALLE_DOSIS.display_name] = description

def map_column_name(col):
    column_mapping = Column.get_mapping()

    col_norm = normalize_str(col)
    # Check for exact match first (for 'de')
    if col_norm in column_mapping:
        return column_mapping[col_norm]
    # Then check for substring matches
    for pattern, name in column_mapping.items():
        if pattern in col_norm and pattern != Column.DE.key:
            return name
    return col

def normalize_str(texto):
    if texto is None: return ""
    texto = str(texto).lower()
    return ''.join(c for c in unicodedata.normalize('NFD', texto) if unicodedata.category(c) != 'Mn')

def get_resident_name(page):
    if not page: return None
    pattern = r"Residente\s*:\s*(.+?)(?=\s+Fecha|\s+Planta|\n)"
    match = re.search(pattern, page, re.IGNORECASE)
    return match.group(1).strip() if match else None

def is_dosis_description(text):
    if not text: return False
    t = str(text).lower()
    keywords = ['diario:', 'semanal:', 'mensual:', 'cada ', 'uff', 'durante el', 'antes del', 'en la noche']
    return any(k in t for k in keywords)

# Función necesaria para encontrar la imagen cuando ya está compilado
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def show_splash():
    root = tk.Tk()
    
    # Quitar bordes y barra de título
    root.overrideredirect(True)
    
    # Cargar imagen (Asegúrate de usar el PNG, no el ICO para esto)
    # PyInstaller necesita que le digas dónde está el archivo
    image_path = resource_path("assets/splash.png") 
    
    try:
        img = PhotoImage(file=image_path)
    except Exception as e:
        print(f"Error cargando splash: {e}")
        root.destroy()
        return

    # Dimensiones de la imagen
    width = img.width()
    height = img.height()
    
    # Centrar en pantalla
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    label = tk.Label(root, image=img, bg='white')
    label.pack()
    
    # Forzar actualización para que se pinte
    root.update()
    
    # Simular tiempo de carga (o cargar tus cosas aquí)
    time.sleep(3)