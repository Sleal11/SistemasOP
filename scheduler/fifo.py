import time
from .models import Process, AlgorithmResult

def run_fifo(processes: list[Process]) -> AlgorithmResult:

    procs = [p.copy() for p in processes]
    start_ns = time.perf_counter_ns()
    sorted_procs = sorted(procs, key=lambda p: p.ti)
    current_time = 0
    for p in sorted_procs:
        if current_time < p.ti:
            current_time = p.ti
        current_time += p.t
        p.tf = current_time
        p.calculate_metrics()
        
    end_ns = time.perf_counter_ns()
    exec_time_ns = end_ns - start_ns
    
    return AlgorithmResult("FIFO (First In First Out)", sorted_procs, exec_time_ns)