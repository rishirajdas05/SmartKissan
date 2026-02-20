CROP_PRICE = {
    "Rice": 2200,
    "Maize": 1800,
    "Wheat": 2100,
    "Cotton": 6000,
    "Sugarcane": 300
}

YIELD_PER_ACRE = {
    "Rice": 20,
    "Maize": 18,
    "Wheat": 16,
    "Cotton": 10,
    "Sugarcane": 40
}

def estimate_profit(crop, area=1):
    price = CROP_PRICE.get(crop, 1500)
    yield_amt = YIELD_PER_ACRE.get(crop, 15)
    return price * yield_amt * area
