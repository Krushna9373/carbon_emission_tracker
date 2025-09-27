import pandas as pd

class CarbonCalculator:
    def __init__(self, dataset_path='emission_factors.csv'):
        self.factors = pd.read_csv(dataset_path)

    def get_emission_factor(self, category, activity):
        row = self.factors[
            (self.factors['Category'] == category) &
            (self.factors['Activity'] == activity)
        ]
        if not row.empty:
            return row.iloc[0]['Emission_Factor (kg CO₂e/unit)']
        else:
            return 0

    def calculate_emission(self, inputs: dict):
        total_emission = 0
        details = {}
        for item in inputs:
            category = item['category']
            activity = item['activity']
            amount = item['amount']
            factor = self.get_emission_factor(category, activity)
            emission = factor * amount
            total_emission += emission
            details[f"{category} - {activity}"] = emission
        return total_emission, details
