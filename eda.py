import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/student_data.csv")

# Show data
print(df.head())

# Scatter Plot
plt.scatter(df["StudyHours"], df["Marks"])

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

plt.show()