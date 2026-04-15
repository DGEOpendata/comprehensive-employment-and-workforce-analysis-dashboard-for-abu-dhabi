python
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# Load Employment and Workforce Demographics dataset
data = pd.read_csv('Employment_Demographics_2018-2023.csv')

# Sample Analysis: Employment trends over the years
employment_trends = data.groupby(['Year'])['Employment_Rate'].mean().reset_index()

# Plotting the employment trends
plt.figure(figsize=(10, 6))
plt.plot(employment_trends['Year'], employment_trends['Employment_Rate'], marker='o', linestyle='-', color='blue')
plt.title('Employment Rate Trends (2018-2023)')
plt.xlabel('Year')
plt.ylabel('Employment Rate (%)')
plt.grid(True)
plt.show()

# Create an interactive chart using Plotly
fig = px.line(employment_trends, x='Year', y='Employment_Rate', title='Employment Rate Trends (2018-2023)', markers=True)
fig.show()

# Save the processed data to an Excel file
employment_trends.to_excel('Employment_Trends_Analysis.xlsx', index=False)

# Display workforce composition by industry
composition_by_industry = data.groupby(['Industry'])['Workforce_Count'].sum().reset_index()
fig = px.bar(composition_by_industry, x='Industry', y='Workforce_Count', title='Workforce Composition by Industry')
fig.show()
