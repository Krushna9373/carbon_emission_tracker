import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io
from carbon_calculator import CarbonCalculator

# Initialize calculator and data
calculator = CarbonCalculator()
df = calculator.factors

st.title(" 🌍 Daily Carbon Emission Tracker🌍")
st.write("♻️Track your estimated daily carbon footprint across various activities.♻️")

categories = sorted(df['Category'].unique())
user_inputs = []

st.header(" Select Your Daily Activities")

# User input section
for category in categories:
    st.subheader(f"🔹 {category}")
    activities = sorted(df[df['Category'] == category]['Activity'].unique())

    for activity in activities:
        unit = df[(df['Category'] == category) & (df['Activity'] == activity)]['Unit'].values[0]
        amount = st.number_input(
            label=f"{activity} ({unit})",
            min_value=0.0,
            step=0.1,
            key=f"{category}-{activity}"
        )
        if amount > 0:
            user_inputs.append({
                "category": category,
                "activity": activity,
                "amount": amount
            })

# Calculate emissions on button click
if st.button("Calculate Emissions"):
    if not user_inputs:
        st.warning(" Please enter at least one activity.")
    else:
        total_emission, details = calculator.calculate_emission(user_inputs)
        st.success(f" 🌱Total Daily Emissions: {total_emission:.2f} kg CO₂e")

        breakdown_df = pd.DataFrame(list(details.items()), columns=["Activity", "Emissions (kg CO₂e)"])
        st.subheader(" Emission Breakdown")
        st.dataframe(breakdown_df)

        fig, ax = plt.subplots()
        ax.pie(
            breakdown_df["Emissions (kg CO₂e)"],
            labels=breakdown_df["Activity"],
            autopct='%1.1f%%'
        )
        ax.set_title(f"Emissions Breakdown (Total: {total_emission:.2f} kg CO₂e)")
        ax.axis('equal')
        st.pyplot(fig)


        csv_buffer = io.StringIO()
        csv_buffer.write(f"Total Daily Emissions: {total_emission:.2f} kg CO₂e\n\n")
        breakdown_df.to_csv(csv_buffer, index=False)
        csv_data = csv_buffer.getvalue()
        csv_buffer.close()

        st.download_button(
            label=" Download Report as CSV",
            data=csv_data,
            file_name="daily_carbon_emissions_report.csv",
            mime="text/csv"
        )

        text_report = f"Total Daily Emissions: {total_emission:.2f} kg CO₂e\n\n"
        for activity, emission in details.items():
            text_report += f"{activity}: {emission:.2f} kg CO₂e\n"

        st.download_button(
            label=" 📥Download Report as Text",
            data=text_report,
            file_name="",
            mime="text/plain/application/pdf"
            
        )