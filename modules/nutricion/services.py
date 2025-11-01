def calcular_IMC(estatura, peso):
    """
    Calcular el Índice de masa corporal
    Fórmula: peso (kg) / (estatura (m) ^ 2)
    """
    try:
        imc = peso/(estatura**2)
        return round(imc, 2)
    except ZeroDivisionError:
        return None