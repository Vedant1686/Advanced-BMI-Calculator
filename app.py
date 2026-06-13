import customtkinter as ctk
from tkinter import messagebox
from bmi_logic import (
    calculate_bmi,
    estimate_body_fat,
    ideal_weight_range,
    calculate_calories,
    get_recommendation
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.geometry("700x800")
root.title("Advanced BMI Calculator")

# ======================
# Title
# ======================
title = ctk.CTkLabel(
    root,
    text="Advanced BMI Calculator",
    font=("Arial", 30, "bold")
)
title.pack(pady=20)

# ======================
# Inputs
# ======================
weight_entry = ctk.CTkEntry(
    root,
    width=300,
    placeholder_text="Enter Weight (kg)"
)
weight_entry.pack(pady=10)

height_entry = ctk.CTkEntry(
    root,
    width=300,
    placeholder_text="Enter Height"
)
height_entry.pack(pady=10)

height_unit = ctk.CTkOptionMenu(
    root,
    values=["cm", "m", "ft"]
)
height_unit.pack(pady=10)

age_entry = ctk.CTkEntry(
    root,
    width=300,
    placeholder_text="Enter Age"
)
age_entry.pack(pady=10)

gender_menu = ctk.CTkOptionMenu(
    root,
    values=["Male", "Female"]
)
gender_menu.pack(pady=10)

# ======================
# BMI Meter
# ======================
meter = ctk.CTkProgressBar(root, width=450)
meter.pack(pady=20)
meter.set(0)

# ======================
# Result Labels
# ======================
result_label = ctk.CTkLabel(
    root,
    text="",
    font=("Arial", 22)
)
result_label.pack(pady=20)

extra_label = ctk.CTkLabel(
    root,
    text="",
    font=("Arial", 18),
    wraplength=600,
    justify="left"
)
extra_label.pack(pady=15)


# ======================
# Calculate Function
# ======================
def calculate():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        age = int(age_entry.get())
        unit = height_unit.get()
        gender = gender_menu.get()

        bmi, category, color = calculate_bmi(
            weight,
            height,
            unit
        )

        # Convert height to cm for calories
        if unit == "cm":
            height_cm = height
        elif unit == "m":
            height_cm = height * 100
        else:
            height_cm = height * 30.48

        fat = estimate_body_fat(
            bmi,
            age,
            gender
        )

        ideal_min, ideal_max = ideal_weight_range(
            height,
            unit
        )

        calories = calculate_calories(
            weight,
            height_cm,
            age,
            gender
        )

        recommendation = get_recommendation(category)

        progress = min(bmi / 40, 1)
        meter.set(progress)
        meter.configure(progress_color=color)

        result_label.configure(
            text=(
                f"BMI: {bmi}\n"
                f"Category: {category}\n"
                f"Body Fat: {fat}%"
            ),
            text_color=color
        )

        extra_label.configure(
            text=(
                f"Ideal Weight Range: {ideal_min} - {ideal_max} kg\n"
                f"Daily Calories Needed: {calories} kcal\n\n"
                f"Recommendation:\n{recommendation}"
            )
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            "Please enter valid values"
        )


# ======================
# Button
# ======================
calc_btn = ctk.CTkButton(
    root,
    text="Calculate BMI",
    command=calculate,
    width=200
)
calc_btn.pack(pady=20)

root.mainloop()