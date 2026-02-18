import os
import folium
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from folium.plugins import HeatMap
import plotly.express as px

np.random.seed(42)
data = {"Location": np.random.choice(["MI Road", "Tonk Road", "Vaishali Nagar", "Malviya Nagar", "C-Scheme"],size = 500),
        "Date": pd.date_range("2025-01-01", "2025-01-07", freq= "h").repeat(4)[:500],
        "vehicle count": np.random.randint(50,500,500),
        "Latitude": np.random.uniform(26.8,26.9,500),
        "Longitude": np.random.uniform(75.7,75.8,500)
        }
df = pd.DataFrame(data)

#analyze traffic pattern
#groupby location and time to see traffic trends

traffic_trends = df.groupby([df['Date'].dt.hour,'Location'])['vehicle count'].mean().reset_index()
traffic_trends.columns = ['Hours','Location','Avg Vehicle count']

#visualize traffic pattern with seaborn
#matplotlib
plt.figure(figsize= (12, 6))
sns.lineplot(data = traffic_trends, x ='Hours',y = 'Avg Vehicle count', hue='Location', markers="o")
plt.title("Traffic patterns at different times of day")
plt.xlabel("Hours of the day")
plt.ylabel("Avg Vehicle count")
plt.grid()
plt.show()

Location_traffic =df.groupby(['Latitude', 'Longitude'])['vehicle count'].sum().reset_index()

#generate map
#Heatmap and folium


jaipur_map = folium.Map(location=[26.9, 75.8], zoom_start=12)
HeatMap(Location_traffic[['Latitude', 'Longitude', 'vehicle count']].values.tolist()).add_to(jaipur_map)

# Save to same folder as this script
output_file = "traffic_analysis_map.html"
jaipur_map.save(output_file)

# Confirm path
print("Map saved at:", os.path.abspath(output_file))


# plotly
fig = px.scatter(
        traffic_trends,
        x ="Hours",
        y = "Avg Vehicle count",
        color = "Location",
        title = "Traffic trends by Hour",
        labels ={"Avg Vehicle count": "Average Vehicle count", "Hours": "Hours of day "},
)
fig.show()
df.to_csv("jaipur_traffic_data.csv",index=False)
print("Data saved to 'jaipur_traffic_data.csv'.")

 