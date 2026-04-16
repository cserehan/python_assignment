"""Create a table showing information about 5 states such as:
a) Name of the state
b) Area
c) Population
Generate the following reports:
a) Print the complete information of states
b) Print the name of the State having largest Area
c) Print the name of State having largest population
d) Create a mechanism to calculate the population density of States
e) Determine the name of State with highest population density
c) Print the name of State having largest population
d) Create a mechanism to calculate the population density of States
e) Determine the name of State with highest population density
"""

# Pandas Program for State Information

import pandas as pd

# Input data for 5 states
states = []
for i in range(5):
    print(f"\nEnter details for State {i+1}")
    name = input("State Name: ")
    area = float(input("Area: "))
    population = int(input("Population: "))
    states.append([name, area, population])

# Create DataFrame
df = pd.DataFrame(states, columns=["State", "Area", "Population"])

# a) Complete information
print("\n--- Complete State Information ---")
print(df)

# b) State with largest area
print("\nState with Largest Area:")
print(df.loc[df['Area'].idxmax(), 'State'])

# c) State with largest population
print("\nState with Largest Population:")
print(df.loc[df['Population'].idxmax(), 'State'])

# d) Calculate population density
df['Density'] = df['Population'] / df['Area']
print("\n--- With Population Density ---")
print(df)

# e) State with highest density
print("\nState with Highest Population Density:")
print(df.loc[df['Density'].idxmax(), 'State'])