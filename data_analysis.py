import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime

# Load the dataset
df = pd.read_csv('All_Diets.csv')

# --- DATA CLEANING ---
# Handle missing data (fill missing numeric values with mean)
numeric_cols = ['Protein(g)', 'Carbs(g)', 'Fat(g)']
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# --- CALCULATIONS ---
# 1. Average macro-nutrient content for each diet type
avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()

# 2. Top 5 protein-rich recipes for each diet type
top_protein = df.sort_values('Protein(g)', ascending=False).groupby('Diet_type').head(5)

# 3. Diet type with the highest average protein
highest_avg_protein_diet = avg_macros['Protein(g)'].idxmax()

# 4. Most common cuisines for each diet type
common_cuisines = df.groupby('Diet_type')['Cuisine_type'].agg(lambda x: x.mode().iloc[0])

# 5. New metrics: Protein-to-Carbs and Carbs-to-Fat ratios
df['Protein_to_Carbs_ratio'] = df['Protein(g)'] / df['Carbs(g)'].replace(0, np.nan)
df['Carbs_to_Fat_ratio'] = df['Carbs(g)'] / df['Fat(g)'].replace(0, np.nan)

# --- DISPLAY RESULTS ---
print(f"Analysis Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("\n--- Average Macronutrients ---")
print(avg_macros)
print(f"\nDiet with highest average protein: {highest_avg_protein_diet}")
print("\n--- Top 5 Protein Recipes per Diet (Sample) ---")
print(top_protein[['Diet_type', 'Recipe_name', 'Protein(g)']].head(10))

# --- VISUALIZATION ---
# 1. Bar chart for average macro-nutrients
avg_macros.plot(kind='bar', figsize=(10, 6))
plt.title('Average Macro-nutrient Content by Diet Type')
plt.ylabel('Grams (g)')
plt.savefig('avg_macros_bar.png')

# 2. Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(avg_macros, annot=True, cmap='YlGnBu', fmt='.2f')
plt.title('Heatmap: Macronutrients vs Diet Type')
plt.savefig('macros_heatmap.png')

# 3. Scatter plot
plt.figure(figsize=(12, 6))
sns.scatterplot(data=top_protein, x='Cuisine_type', y='Protein(g)', hue='Diet_type', s=100)
plt.title('Top 5 Protein-Rich Recipes across Cuisines')
plt.xticks(rotation=45)
plt.savefig('top_protein_scatter.png')

print("\nVisualizations saved: avg_macros_bar.png, macros_heatmap.png, top_protein_scatter.png")
