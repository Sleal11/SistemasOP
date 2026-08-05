import copy

class Process:
    def __init__(self, name: str, ti: int, t: int):
        self.name = name         
        self.ti = int(ti)         
        self.t = int(t)           
        
        self.tf = 0               
        self.T = 0                
        self.E = 0                
        self.I = 0.0              
        
        self.remaining_time = int(t)

    def calculate_metrics(self):
        self.T = self.tf - self.ti
        self.E = self.T - self.t
        if self.T > 0:
            self.I = self.t / self.T
        else:
            self.I = 0.0

    def copy(self):
        return Process(self.name, self.ti, self.t)

    def to_dict(self):
        return {
            "actividad": self.name,
            "ti": self.ti,
            "t": self.t,
            "tf": self.tf,
            "T": self.T,
            "E": self.E,
            "I": round(self.I, 4)
        }


class AlgorithmResult:
    def __init__(self, algorithm_name: str, processes: list, execution_time_ns: int, quantum: int = None):
        self.algorithm_name = algorithm_name
        self.processes = processes
        self.execution_time_ns = execution_time_ns
        self.execution_time_ms = execution_time_ns / 1_000_000.0
        self.quantum = quantum
        self.avg_T = 0.0
        self.avg_E = 0.0
        self.avg_I = 0.0
        self._calculate_averages()

    def _calculate_averages(self):
        if not self.processes:
            return
        n = len(self.processes)
        self.avg_T = sum(p.T for p in self.processes) / n
        self.avg_E = sum(p.E for p in self.processes) / n
        self.avg_I = sum(p.I for p in self.processes) / n
