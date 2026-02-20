# SmartKissan/css/models.py

from django.db import models


class CropInput(models.Model):
    # N-P-K (Nitrogen, Phosphorus, Potassium)
    nitrogen = models.FloatField()
    phosphorus = models.FloatField()
    potassium = models.FloatField()

    # Environmental factors
    temperature = models.FloatField()
    humidity = models.FloatField()
    ph = models.FloatField()
    rainfall = models.FloatField()

    def __str__(self):
        return f"N={self.nitrogen}, P={self.phosphorus}, K={self.potassium}"

    def recommend_crop(N, P, K, temperature, humidity, ph):
        # Temporary placeholder logic — replace with real model later
        if temperature > 25 and ph < 7:
            return "Cotton"
        elif ph > 7.5:
            return "Wheat"
        else:
            return "Sugarcane"
