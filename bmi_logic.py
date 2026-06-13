def convert_height_to_cm(height, unit):
    if unit == "cm":
        return height
    elif unit == "m":
        return height * 100
    elif unit == "ft":
        return height * 30.48
    return height


def calculate_bmi(weight, height, unit):
    height_cm = convert_height_to_cm(height, unit)
    height_m = height_cm / 100

    bmi = weight / (height_m ** 2)

    if bmi < 18.5:
        category = "Underweight"
        color = "blue"
    elif bmi < 25:
        category = "Normal"
        color = "green"
    elif bmi < 30:
        category = "Overweight"
        color = "orange"
    else:
        category = "Obese"
        color = "red"

    return round(bmi, 2), category, color


def estimate_body_fat(bmi, age, gender):
    if gender == "Male":
        fat = (1.20 * bmi) + (0.23 * age) - 16.2
    else:
        fat = (1.20 * bmi) + (0.23 * age) - 5.4

    return round(fat, 2)


def ideal_weight_range(height, unit):
    height_cm = convert_height_to_cm(height, unit)
    height_m = height_cm / 100

    min_weight = 18.5 * (height_m ** 2)
    max_weight = 24.9 * (height_m ** 2)

    return round(min_weight, 1), round(max_weight, 1)


def calculate_calories(weight, height_cm, age, gender):
    if gender == "Male":
        bmr = 10 * weight + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height_cm - 5 * age - 161

    return round(bmr, 2)


def get_recommendation(category):
    if category == "Underweight":
        return "Increase calorie intake and do strength training."

    elif category == "Normal":
        return "Maintain current diet and exercise regularly."

    elif category == "Overweight":
        return "Reduce calorie intake and add cardio."

    else:
        return "Consult a doctor and follow a weight-loss plan."