import streamlit as st

st.title("NutriClass – Food Classification App")
st.write("Classify food based on calories")

def nutrition_category(calories):
    if calories < 100:
        return "Low Nutrition"
    elif calories < 300:
        return "Medium Nutrition"
    else:
        return "High Nutrition"

calories = st.number_input("Enter Calories", min_value=0)

if st.button("Predict Nutrition Category"):
    category = nutrition_category(calories)
    st.success(f"Nutrition Category: {category}")
