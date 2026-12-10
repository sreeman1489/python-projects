import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
data = {
    'Size': [1000, 1200, 1500, 1800, 2000],
    'Bedrooms': [2, 2, 3, 3, 4],
    'Price': [50, 60, 75, 90, 110]}

df = pd.DataFrame(data)

# Visualization
plt.scatter(df['Size'], df['Price'])
plt.xlabel("Size (sq ft)")
plt.ylabel("Price (₹ lakhs)")
plt.title("House Size vs Price")
plt.show()
