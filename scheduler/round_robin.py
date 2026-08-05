import time
from collections import deque
from .models import Process, AlgorithmResult

def run_round_robin(processes: list[Process], quantum: int = 4) -> AlgorithmResult:
    procs = [p.copy() for p in processes]
    
    start_ns = time.perf_counter_ns()
    
    unallocated = sorted(procs, key=lambda p: p.ti)
    ready_queue = deque()
    completed_procs = []
    
    current_time = 0
    
    while unallocated or ready_queue:
        arrived = [p for p in unallocated if p.ti <= current_time]
        for p in arrived:
            ready_queue.append(p)
            unallocated.remove(p)
            
        if not ready_queue:
            next_ti = unallocated[0].ti
            current_time = next_ti
            arrived = [p for p in unallocated if p.ti <= current_time]
            for p in arrived:
                ready_queue.append(p)
                unallocated.remove(p)
                
        current_proc = ready_queue.popleft()
        
        time_slice = min(current_proc.remaining_time, quantum)
        current_time += time_slice
        current_proc.remaining_time -= time_slice
        
        arrived_during_slice = [p for p in unallocated if p.ti <= current_time]
        for p in arrived_during_slice:
            ready_queue.append(p)
            unallocated.remove(p)
            
        if current_proc.remaining_time > 0:
            ready_queue.append(current_proc)
        else:
            current_proc.tf = current_time
            current_proc.calculate_metrics()
            completed_procs.append(current_proc)
            
    end_ns = time.perf_counter_ns()
    exec_time_ns = end_ns - start_ns
    
    return AlgorithmResult(f"Round Robin (Q={quantum})", completed_procs, exec_time_ns, quantum=quantum)
