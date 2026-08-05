from .models import AlgorithmResult

def compare_results(results: list[AlgorithmResult]) -> dict:

    comparison = []
    for r in results:
        comparison.append({
            "algoritmo": r.algorithm_name,
            "avg_T": round(r.avg_T, 4),
            "avg_E": round(r.avg_E, 4),
            "avg_I": round(r.avg_I, 4),
            "exec_time_ms": round(r.execution_time_ms, 4),
            "exec_time_ns": r.execution_time_ns
        })
        
    best_by_E = min(results, key=lambda r: r.avg_E)
    best_by_T = min(results, key=lambda r: r.avg_T)
    best_by_I = max(results, key=lambda r: r.avg_I)
    
    summary_lines = []
    summary_lines.append("=" * 70)
    summary_lines.append("           TABLA COMPARATIVA DE ALGORITMOS DE PLANIFICACIÓN")
    summary_lines.append("=" * 70)
    summary_lines.append(f"{'Algoritmo':<25} | {'Prom T (tf-ti)':<14} | {'Prom E (T-t)':<12} | {'Prom I (t/T)':<12} | {'Tiempo Calc (ms)':<15}")
    summary_lines.append("-" * 88)
    for c in comparison:
        summary_lines.append(f"{c['algoritmo']:<25} | {c['avg_T']:<14.4f} | {c['avg_E']:<12.4f} | {c['avg_I']:<12.4f} | {c['exec_time_ms']:<15.4f}")
    summary_lines.append("=" * 88)
    summary_lines.append("\nANÁLISIS Y DICTAMEN:")
    summary_lines.append(f"- Menor tiempo promedio de espera (Prom E): {best_by_E.algorithm_name} con {best_by_E.avg_E:.4f} unidades.")
    summary_lines.append(f"- Menor tiempo promedio de permanencia (Prom T): {best_by_T.algorithm_name} con {best_by_T.avg_T:.4f} unidades.")
    summary_lines.append(f"- Mayor índice promedio de rendimiento (Prom I): {best_by_I.algorithm_name} con {best_by_I.avg_I:.4f}.")
    
    dictamen = (
        f"\n CONCLUSIÓN: El mejor algoritmo global es '{best_by_E.algorithm_name}' "
        f"debido a que minimiza el tiempo medio de espera de las actividades (Prom E = {best_by_E.avg_E:.4f}), "
        f"ofreciendo el mejor tiempo de respuesta y servicio general."
    )
    summary_lines.append(dictamen)
    
    full_text = "\n".join(summary_lines)
    
    return {
        "comparison_data": comparison,
        "best_algorithm": best_by_E.algorithm_name,
        "summary_text": full_text
    }
