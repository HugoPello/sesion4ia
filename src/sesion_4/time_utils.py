# src/time_utils.py

import re
from datetime import datetime

def calculate_duration(start: str, end: str) -> int:
    """
    Calcula la duración en minutos entre dos horas en formato HH:MM
    """
    fmt = "%H:%M"
    time_pattern = re.compile(r"^\d{2}:\d{2}$")

    if not time_pattern.match(start):
        raise ValueError(f"Invalid start time format: {start}. Expected HH:MM.")
    if not time_pattern.match(end):
        raise ValueError(f"Invalid end time format: {end}. Expected HH:MM.")

    start_dt = datetime.strptime(start, fmt)
    end_dt = datetime.strptime(end, fmt)

    delta = end_dt - start_dt
    duration = int(delta.total_seconds() / 60)
    
    # Si la duración es negativa, significa que cruzó la medianoche
    if duration < 0:
        duration += 1440
        
    return duration


def is_valid_shift(start: str, end: str) -> bool:
    """
    Un turno es válido si dura entre 30 minutos y 8 horas
    """
    duration = calculate_duration(start, end)
    return 30 <= duration <= 480