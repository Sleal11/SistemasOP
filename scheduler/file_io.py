import csv
import os
from .models import Process, AlgorithmResult

def read_processes_from_file(filepath: str) -> list[Process]:

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"El archivo '{filepath}' no existe.")
        
    ext = os.path.splitext(filepath)[1].lower()
    processes = []
    
    if ext in ['.csv', '.txt']:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        for line in lines:
            line_clean = line.strip()
            if not line_clean or line_clean.startswith('#') or line_clean.lower().startswith('actividad'):
                continue

            cleaned = line_clean.replace('(', '').replace(')', '').replace('"', '').replace("'", "")

            if ',' in cleaned:
                parts = [p.strip() for p in cleaned.split(',')]
            elif ';' in cleaned:
                parts = [p.strip() for p in cleaned.split(';')]
            else:
                parts = cleaned.split()
                
            if len(parts) >= 3:
                name, ti, t = parts[0], parts[1], parts[2]
                processes.append(Process(name, int(ti), int(t)))
            elif len(parts) == 2:
                name = f"P{len(processes)+1}"
                ti, t = parts[0], parts[1]
                processes.append(Process(name, int(ti), int(t)))
                
    elif ext == '.xlsx':
        try:
            import openpyxl
            wb = openpyxl.load_workbook(filepath)
            sheet = wb.active
            for row in sheet.iter_rows(values_only=True):
                if not row or row[0] is None:
                    continue
                row_str = [str(cell).strip() for cell in row if cell is not None]
                if row_str[0].lower() in ['actividad', 'nombre', 'process', 'id']:
                    continue
                if len(row_str) >= 3:
                    name, ti, t = row_str[0], row_str[1], row_str[2]
                    processes.append(Process(name, int(ti), int(t)))
        except ImportError:
            raise ImportError("La librería 'openpyxl' no está instalada. Para leer archivos .xlsx instala openpyxl (pip install openpyxl) o usa .csv/.txt.")
    else:
        raise ValueError(f"Formato de archivo '{ext}' no soportado. Use .csv, .txt o .xlsx.")
        
    return processes


def export_results_to_txt(filepath: str, results: list[AlgorithmResult], comparison_info: dict) -> None:

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write("========================================================================================\n")
        f.write("                 REPORTE DE RESULTADOS DE PLANIFICACIÓN DE CPU\n")
        f.write("========================================================================================\n\n")
        
        for r in results:
            f.write(f"----------------------------------------------------------------------------------------\n")
            f.write(f" ALGORITMO: {r.algorithm_name}\n")
            f.write(f" Tiempo de ejecución del cálculo: {r.execution_time_ms:.4f} ms ({r.execution_time_ns} ns)\n")
            f.write(f"----------------------------------------------------------------------------------------\n")
            f.write(f"{'Actividad':<10} | {'ti (inicial)':<12} | {'t (actividad)':<14} | {'tf (final)':<12} | {'T (tf-ti)':<10} | {'E (T-t)':<10} | {'I (t/T)':<10}\n")
            f.write("-" * 88 + "\n")

            display_procs = sorted(r.processes, key=lambda p: p.name)
            for p in display_procs:
                f.write(f"{p.name:<10} | {p.ti:<12} | {p.t:<14} | {p.tf:<12} | {p.T:<10} | {p.E:<10} | {p.I:<10.4f}\n")
                
            f.write("-" * 88 + "\n")
            f.write(f"PROMEDIOS -> Prom T: {r.avg_T:.4f} | Prom E: {r.avg_E:.4f} | Prom I: {r.avg_I:.4f}\n\n")
            
        f.write("\n" + comparison_info["summary_text"] + "\n")
