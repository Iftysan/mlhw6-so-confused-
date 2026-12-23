import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('customers.csv')

# Display basic information about the dataset
df.head()
df.info()
df.describe()

# Rename columns for easier access
df.rename(columns={'Annual Income (k$)': 'Income', 'Spending Score (1-100)': 'SpendScore'}, inplace=True)
df.head()

# Heatmap to show correlations between numerical columns
sns.heatmap(df.select_dtypes(include='number').corr(), annot=True)
plt.show()

# Pie chart for gender distribution
plt.figure(figsize=(7, 7))
size = df['Gender'].value_counts()
label = ['Female', 'Male']
color = ['Pink', 'Blue']
explode = [0, 0.1]
plt.pie(size, explode=explode, labels=label, colors=color, shadow=True)
plt.legend()
plt.show()

# Countplot for Age distribution
plt.figure(figsize=(10, 5))
sns.countplot(x=df['Age'])  # Added 'x=' to specify the column
plt.xticks(rotation=90)
plt.show()

# Boxplot for SpendScore by Gender
sns.boxplot(x=df['Gender'], y=df['SpendScore'])  # Ensure 'SpendScore' is correct
plt.show()

# Countplot for Income distribution
plt.figure(figsize=(15, 5))
sns.countplot(x=df['Income'])  # Added 'x=' to specify the column
plt.show()