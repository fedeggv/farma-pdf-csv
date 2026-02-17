import pdfplumber
import pandas as pd
import sys
import os
import tkinter as tk
from tkinter import filedialog, messagebox
import traceback

from columns import Column
from utils import create_registry, append_dose_description, map_column_name, normalize_str, get_resident_name, is_dosis_description, show_splash

def convert_pdf_to_csv(pdf_location):
    file_suffix = "_PROCESADO.csv"
    output_csv = os.path.splitext(pdf_location)[0] + file_suffix
    
    data = []

    with pdfplumber.open(pdf_location) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            
            current_pacient = get_resident_name(page_text)

            tables = page.extract_tables()

            for table in tables:
                df = pd.DataFrame(table)
                if df.empty: continue

                header_index = -1
                for idx, row in df.head(5).iterrows():
                    row_str = " ".join(row.fillna('').astype(str)).lower()
                    row_norm = normalize_str(row_str)
                    if Column.MEDICACION.key in row_norm and Column.VIA.key in row_norm:
                        header_index = idx
                        break
                
                if header_index == -1: continue

                # Adjust header and clean column names
                df.columns = df.iloc[header_index]
                df = df.iloc[header_index + 1:].reset_index(drop=True)
                df.columns = [str(col).replace('\n', ' ').strip() for col in df.columns]

                mapped_cols = {col: map_column_name(col) for col in df.columns}
                
                df = df.rename(columns=mapped_cols)
                if Column.MEDICACION.display_name not in df.columns: continue

                
                # Logic for handling medication rows and their dose descriptions
                current_registry = None 

                for idx, row in df.iterrows():
                    medication_raw = row.get(Column.MEDICACION.display_name, '')
                    is_medication_row = pd.notna(medication_raw) and str(medication_raw).strip() != ''
                    medication_normalized = str(medication_raw).strip() if pd.notna(medication_raw) else ""
                    

                    if is_medication_row:
                        # Save previous registry if exists
                        if current_registry:
                            data.append(current_registry)
                        
                        # Start a new registry
                        current_registry = create_registry(current_pacient, row, medication_normalized)

                    elif current_registry is not None:
                        row_cells = [str(x).strip() for x in row.values if pd.notna(x) and str(x).strip() != '']
                        
                        for cell_text in row_cells:
                            # If it looks like a dose instruction, append it to the current registry's Detalle_Dosis
                            if is_dosis_description(cell_text):
                                append_dose_description(current_registry, cell_text)

                # Save last registry of the table if exists
                if current_registry:
                    data.append(current_registry)

    # Create final DataFrame and save to CSV
    if data:
        df_final = pd.DataFrame(data)
        df_final = df_final.fillna('')
        
        final_columns = Column.get_display_names()
        
        for c in final_columns:
            if c not in df_final.columns: df_final[c] = ''
            
        df_final = df_final[final_columns]

        df_final.to_csv(output_csv, index=False, sep=';', encoding='utf-8-sig')
        return output_csv, len(df_final)
    else:
        return None, 0

# --- GUI ---

# --- GUI HELPER FUNCTIONS ---

def show_processing_window(root):
    """
    Creates a simple floating window to show activity.
    Text is in Spanish for the user.
    """
    processing_window = tk.Toplevel(root)
    processing_window.title("Procesando...")
    processing_window.geometry("300x100")
    
    # Center the window on the screen
    x = root.winfo_screenwidth() // 2 - 150
    y = root.winfo_screenheight() // 2 - 50
    processing_window.geometry(f"+{x}+{y}")
    
    # Label in Spanish
    lbl = tk.Label(
        processing_window, 
        text="Procesando el PDF...\nPor favor, espere.", 
        font=("Arial", 11)
    )
    lbl.pack(expand=True, fill='both')
    
    # Force update so the window renders immediately before the script freezes doing work
    processing_window.update()
    return processing_window

# --- MAIN GUI LOOP ---

if __name__ == "__main__":
    show_splash()  # Show splash screen at startup
    root = tk.Tk()
    root.withdraw() # Hide the main window

    app_running = True

    try:
        while app_running:
            # 1. Open File Dialog (Spanish Title)
            pdf_file = filedialog.askopenfilename(
                title="Selecciona el PDF con la pauta farmacológica",
                filetypes=[("Archivos PDF", "*.pdf")]
            )

            if pdf_file:
                # 2. Show "Procesando" feedback window
                proc_window = show_processing_window(root)
                
                output_file = None
                rows_number = 0
                
                try:
                    # 3. Process the file (Call your main logic function here)
                    # Note: Ensure your function 'convert_pdf_to_csv' exists and is imported
                    print(f"Processing file: {pdf_file}...")
                    output_file, rows_number = convert_pdf_to_csv(pdf_file) 
                    
                except Exception as process_error:
                    # If processing fails, close the loading window first, then raise error
                    proc_window.destroy()
                    raise process_error

                # 4. Close "Procesando" window
                proc_window.destroy()

                # 5. Show Success/Warning Message (Spanish)
                if output_file and rows_number > 0:
                    messagebox.showinfo(
                        "¡Completado!", 
                        f"Se procesaron {rows_number} medicamentos.\n\nArchivo guardado en:\n{output_file}"
                    )
                else:
                    messagebox.showwarning(
                        "Atención", 
                        "No se encontraron datos válidos en el PDF seleccionado."
                    )
                
                # 6. Loop Question (Spanish)
                answer = messagebox.askyesno("¿Continuar?", "¿Quieres procesar otro archivo?")
                if not answer:
                    app_running = False
            else:
                # User clicked Cancel on file selection -> Exit the app
                print("User cancelled selection.")
                app_running = False

    except Exception as e:
        # Critical Error Handler (Spanish)
        error_msg = traceback.format_exc()
        messagebox.showerror(
            "Error Crítico", 
            f"Ha ocurrido un error inesperado:\n\n{str(e)}\n\n(Envíale una foto de esto a Fede)"
        )
        print(error_msg)
    
    finally:
        # Clean exit
        try:
            root.destroy()
        except:
            pass
        sys.exit()