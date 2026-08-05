import time
from .models import Process, AlgorithmResult

def run_lifo(processes: list[Process]) -> AlgorithmResult:

    procs = [p.copy() for p in processes]
    start_ns = time.perf_counter_ns()
    
    unallocated = sorted(procs, key=lambda p: p.ti)
    ready_stack = []
    completed_procs = []
    
    current_time = 0
    
    while unallocated or ready_stack:
        arrived = [p for p in unallocated if p.ti <= current_time]
        for p in arrived:
            ready_stack.append(p)
            unallocated.remove(p)
            
        if not ready_stack:
            next_ti = unallocated[0].ti
            current_time = next_ti
            arrived = [p for p in unallocated if p.ti <= current_time]
            for p in arrived:
                ready_stack.append(p)
                unallocated.remove(p)
        
        current_proc = ready_stack.pop()
        current_time += current_proc.t
        current_proc.tf = current_time
        current_proc.calculate_metrics()
        completed_procs.append(current_proc)
        
    end_ns = time.perf_counter_ns()
    exec_time_ns = end_ns - start_ns
    
    return AlgorithmResult("LIFO (Last In First Out)", completed_procs, exec_time_ns)
