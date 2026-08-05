# Fuction to gather user inputs
def get_user_input():
    season = input("Enter season (summer/winter/etc.): ").strip().lower()
    plant_type = input("Enter plant type (flower/vegetable/etc.): ").strip().lower()
    return season, plant_type

# Function to get seasonal advice
def get_seasonal_advice(season):
    if season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    elif season == "winter":
        return "Protect your plants from frost with covers.\n"
    else:
        return "No advice for this season."

# Function to get plant type advice
def get_plant_advice(plant_type):
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    elif plant_type == "vegetable":
        return "Keep an eye out for pests!"
    else:
        return "No advice for this type of plant."

#Main execution logic
def main():
    season, plant_type = get_user_input()

    advice = get_seasonal_advice(season)
    advice += get_plant_advice(plant_type)

    print("\n--- Gardening Advice ---")
    print(advice)

if __name__ == "__main__":
    main()
