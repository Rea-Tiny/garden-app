"""Gardening Advice Module
Provides customized recommendations based on season and plant type.
"""

def get_user_input():
    """Prompts the user for seasonal and plant preferences."""
    season = input("Enter season (summer/winter/etc.): ").strip().lower()
    plant_type = input("Enter plant type (flower/vegetable/etc.): ").strip().lower()
    return season, plant_type

def get_seasonal_advice(season):
    """Returns care advice based on the provided season."""
    advice_map = {
        "summer": "Water your plants reguraly and provide some shade.\n",
        "winter": "Protect your plants from frost with covers.\n"
    }
    return advice_map.get(season, "No advice for this season.\n")

def get_plant_advice(plant_type):
    """Return specific advice based on the plant category."""
    advice_map = {
        "flower": "Use fertiliser to encourage blooms.",
        "vegetable": "Keep an eye out for pests!"
    }
    return advice_map.get(plant_type, "No advice for this type of plant.")

def main():
    """Executes the main gardening advice routine."""
    season, plant_type = get_user_input()

    advice = get_seasonal_advice(season)
    advice += get_plant_advice(plant_type)

    print("\n--- Gardening Advice ---")
    print(advice)

if __name__ == "__main__":
    main()
