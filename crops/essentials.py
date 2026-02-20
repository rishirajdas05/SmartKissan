def fertilizer(crop):
    return {
        "Rice": "N:120 P:60 K:40",
        "Maize": "N:100 P:50 K:40",
        "Cotton": "Potassium rich fertilizer",
        "Wheat": "Phosphorus fertilizer",
        "Millet": "Organic manure",
        "Sugarcane": "Nitrogen fertilizer"
    }.get(crop, "Standard fertilizer")

def water_need(crop):
    return {
        "Rice": "High",
        "Maize": "Medium",
        "Wheat": "Low",
        "Cotton": "Medium"
    }.get(crop, "Medium")
