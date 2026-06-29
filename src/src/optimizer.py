def propose_optimizations(issues):
    """Evalúa las frecuencias frente a un umbral crítico para generar planes operacionales."""
    optimizations = []
    for location, count in issues.items():
        if count > 5: 
            optimizations.append(f"Aumentar la frecuencia de buses en {location}")
    return optimizations