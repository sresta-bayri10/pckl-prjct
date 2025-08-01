import pandas as pd
import streamlit as st
import joblib

model = joblib.load("Random_forest_model (2).pkl")

st.title("Energy Consumption Predictor")

model_columns = [
    'num_occupants',
    'house_size_sqft',
    'monthly_income',
    'outside_temp_celsius',
    'year',
    'month',
    'day',
    'season',
    'heating_type_Electric',
    'heating_type_Gas',
    'heating_type_None',
    'cooling_type_AC',
    'cooling_type_Fan',
    'cooling_type_None',
    'manual_override_Y',
    'manual_override_N',
    'is_weekend',
    'temp_above_avg',
    'income_per_person',
    'square_feet_per_person',
    'high_income_flag',
    'low_temp_flag',
    'season_spring',
    'season_summer',
    'season_fall',
    'season_winter',
    'day_of_week_0',
    'day_of_week_6',
    'energy_star_home'
]


st.subheader("Enter the following details:")

num_occupants = st.number_input("Number of Occupants", min_value=1, value=2)
house_size_sqft = st.number_input("House Size (sqft)", min_value=1000, value=1200)
monthly_income = st.number_input("Monthly Income", min_value=0, value=5000)
outside_temp_celsius = st.number_input("Outside Temperature (°C)", value=22.0)
year = st.number_input("Year", value=2025)
month = st.slider("Month", 1, 12, 8)
day = st.slider("Day", 1, 31, 1)
season = st.selectbox("Season", ['spring', 'summer', 'fall', 'winter'])

heating_type = st.radio("Heating Type", ['Electric', 'Gas', 'None'])
cooling_type = st.radio("Cooling Type", ['AC', 'Fan', 'None'])

manual_override = st.radio("Manual Override", ['Y', 'N'])
is_weekend = st.checkbox("Is it a weekend?")
temp_above_avg = st.checkbox("Is temperature above average?")
income_per_person = monthly_income / num_occupants
square_feet_per_person = house_size_sqft / num_occupants
high_income_flag = 1 if monthly_income > 7000 else 0
low_temp_flag = 1 if outside_temp_celsius < 15 else 0
day_of_week_0 = st.checkbox("Is it Monday?")
day_of_week_6 = st.checkbox("Is it Sunday?")
energy_star_home = st.checkbox("Is it an Energy Star certified home?")


input_data = {
    'num_occupants': num_occupants,
    'house_size_sqft': house_size_sqft,
    'monthly_income': monthly_income,
    'outside_temp_celsius': outside_temp_celsius,
    'year': year,
    'month': month,
    'day': day,
    'season': 0,
    'heating_type_Electric': int(heating_type == 'Electric'),
    'heating_type_Gas': int(heating_type == 'Gas'),
    'heating_type_None': int(heating_type == 'None'),
    'cooling_type_AC': int(cooling_type == 'AC'),
    'cooling_type_Fan': int(cooling_type == 'Fan'),
    'cooling_type_None': int(cooling_type == 'None'),
    'manual_override_Y': int(manual_override == 'Y'),
    'manual_override_N': int(manual_override == 'N'),
    'is_weekend': int(is_weekend),
    'temp_above_avg': int(temp_above_avg),
    'income_per_person': income_per_person,
    'square_feet_per_person': square_feet_per_person,
    'high_income_flag': high_income_flag,
    'low_temp_flag': low_temp_flag,
    'season_spring': int(season == 'spring'),
    'season_summer': int(season == 'summer'),
    'season_fall': int(season == 'fall'),
    'season_winter': int(season == 'winter'),
    'day_of_week_0': int(day_of_week_0),
    'day_of_week_6': int(day_of_week_6),
    'energy_star_home': int(energy_star_home)
}

input_df = pd.DataFrame([input_data])

if st.button("Predict Energy Consumption"):
    prediction = model.predict(input_df)
    st.success(f"Predicted Energy Consumption: {prediction[0]:.2f} kWh")