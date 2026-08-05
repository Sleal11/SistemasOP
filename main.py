import sys
import os

from scheduler.models import Process
from scheduler.fifo import run_fifo
from scheduler.lifo import run_lifo
from scheduler.round_robin import run_round_robin
from scheduler.comparator import compare_results
from scheduler.file_io import read_processes_from_file, export_results_to_txt

def print_header():
    print("=" * 88)
    print("      SIMULADOR DE PLANIFICACIÓN DE CPU: FIFO, LIFO Y ROUND ROBIN (RR)")
    print("=" * 88)

def display_algorithm_table(result):
    print(f"\n>>> ALGORITMO: {result.algorithm_name}")
    print(f"    Tiempo medido de cálculo: {result.execution_time_ms:.4f} ms ({result.execution_time_ns} nanosegundos)")
    print("-" * 88)
    print(f"{'Actividad':<10} | {'ti (inicial)':<12} | {'t (actividad)':<14} | {'tf (final)':<12} | {'T (tf-ti)':<10} | {'E (T-t)':<10} | {'I (t/T)':<10}")
    print("-" * 88)
    
    display_procs = sorted(result.processes, key=lambda p: (len(p.name), p.name))
    for p in display_procs:
        print(f"{p.name:<10} | {p.ti:<12} | {p.t:<14} | {p.tf:<12} | {p.T:<10} | {p.E:<10} | {p.I:<10.4f}")
        
    print("-" * 88)
    print(f"PROMEDIOS  | Prom T: {result.avg_T:<10.4f} | Prom E: {result.avg_E:<10.4f} | Prom I: {result.avg_I:<10.4f}")
    print("-" * 88)

def run_simulation(processes: list[Process], quantum: int = 4, output_txt: str = "resultados.txt"):
    print(f"\nProcesando {len(processes)} actividades con Quantum Q = {quantum}...")
    
    res_fifo = run_fifo(processes)
    res_lifo = run_lifo(processes)
    res_rr = run_round_robin(processes, quantum=quantum)
    
    results = [res_fifo, res_lifo, res_rr]
    
    for res in results:
        display_algorithm_table(res)
        
    comp_info = compare_results(results)
    print("\n" + comp_info["summary_text"])
    
    export_results_to_txt(output_txt, results, comp_info)
    print(f"\n[OK] Los resultados completos han sido exportados a '{os.path.abspath(output_txt)}'.")

def manual_input_processes() -> list[Process]:
    processes = []
    print("\n--- INGRESO MANUAL DE ACTIVIDADES ---")
    n_str = input("¿Cuántas actividades desea ingresar?: ").strip()
    if not n_str.isdigit() or int(n_str) <= 0:
        print("Número inválido.")
        return []
    n = int(n_str)
    for i in range(1, n + 1):
        name = input(f"  Nombre de la actividad #{i} (ej. A, B, A1): ").strip()
        ti_str = input(f"  ti (tiempo inicial/llegada) para '{name}': ").strip()
        t_str = input(f"  t (tiempo de la actividad/ráfaga) para '{name}': ").strip()
        processes.append(Process(name, int(ti_str), int(t_str)))
    return processes

def main():
    print_header()
    
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
        quantum = int(sys.argv[2]) if len(sys.argv) > 2 else 4
        processes = read_processes_from_file(filepath)
        run_simulation(processes, quantum=quantum)
        return
        
    while True:
        print("\nMENÚ PRINCIPAL:")
        print("1. Procesar archivo de ejemplo Data.jpg (data.csv) [Quantum Q = 4]")
        print("2. Cargar otro archivo (.csv, .txt, .xlsx)")
        print("3. Ingresar datos manualmente")
        print("4. Salir")
        
        choice = input("Seleccione una opción (1-4): ").strip()
        
        if choice == '1':
            default_csv = "data.csv"
            if os.path.exists(default_csv):
                procs = read_processes_from_file(default_csv)
                run_simulation(procs, quantum=4)
            else:
                print(f"Error: No se encuentra el archivo {default_csv}.")
        elif choice == '2':
            filepath = input("Ingrese la ruta del archivo (.csv, .txt, .xlsx): ").strip()
            if not os.path.exists(filepath):
                print("El archivo especificado no existe.")
                continue
            q_str = input("Ingrese el Quantum Q para Round Robin (por defecto 4): ").strip()
            q = int(q_str) if q_str.isdigit() and int(q_str) > 0 else 4
            try:
                procs = read_processes_from_file(filepath)
                run_simulation(procs, quantum=q)
            except Exception as e:
                print(f"Error al leer archivo: {e}")
        elif choice == '3':
            procs = manual_input_processes()
            if procs:
                q_str = input("Ingrese el Quantum Q para Round Robin (por defecto 4): ").strip()
                q = int(q_str) if q_str.isdigit() and int(q_str) > 0 else 4
                run_simulation(procs, quantum=q)
        elif choice == '4':
            print("¡Gracias por utilizar el simulador!")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()
