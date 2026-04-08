import pytest
from src.sesion_4.time_utils import calculate_duration, is_valid_shift

@pytest.mark.parametrize("start, end, expected", [
    # Casos normales
    ("09:00", "11:00", 120),
    ("14:30", "15:45", 75),
    # Casos borde
    ("08:00", "08:00", 0),
    ("00:00", "23:59", 1439),
    # Casos que cruzan medianoche o parecen "negativos"
    ("10:00", "09:00", 1380), # 23 horas
    ("22:00", "02:00", 240),  # 4 horas
])
def test_calculate_duration_parametrized(start, end, expected):
    """Prueba duraciones válidas usando el patrón Arrange-Act-Assert."""
    # Arrange & Act
    result = calculate_duration(start, end)

    # Assert
    assert result == expected

@pytest.mark.parametrize("start, end", [
    # Inputs inválidos
    ("abc", "10:00"),
    ("08:00", "25:00"),
    ("9:00", "10:00"),  # Falta el cero inicial, no cumple HH:MM
    # Nuevos inputs inválidos
    ("08:60", "09:00"),  # Minuto fuera de rango
    ("08:00", "09:0"),   # Formato de minuto incorrecto
    ("0800", "0900"),    # Falta el separador de dos puntos
])
def test_calculate_duration_invalid_inputs(start, end):
    """Verifica que entradas inválidas lancen ValueError."""
    # Act & Assert
    with pytest.raises(ValueError):
        calculate_duration(start, end)

@pytest.mark.parametrize("start, end, expected", [
    ("09:00", "10:00", True),   # Normal válido (60 min)
    ("09:00", "09:15", False),  # Muy corto (15 min)
    ("09:00", "18:00", False),  # Muy largo (540 min)
    ("08:00", "08:30", True),   # Límite inferior (30 min)
    ("08:00", "16:00", True),   # Límite superior (480 min)
    # Casos de lógica de negocio (medianoche y duraciones largas)
    ("10:00", "09:00", False), # 23 horas es demasiado largo
    ("22:00", "02:00", True),  # 4 horas cruzando medianoche es válido
])
def test_is_valid_shift_parametrized(start, end, expected):
    """Prueba la lógica de validación de turnos."""
    # Arrange & Act
    result = is_valid_shift(start, end)

    # Assert
    assert result == expected