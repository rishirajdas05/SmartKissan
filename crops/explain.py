def explain_crop(crop, soil_ph, rainfall, temperature):
    return (
        f"{crop} is suitable because soil pH {soil_ph}, "
        f"rainfall {rainfall}mm and temperature {temperature}°C "
        f"match ideal growth conditions."
    )
