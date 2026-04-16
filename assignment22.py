"""Import a dataset of new recruitments in companies such as Microsoft, Google, Amazon, IBM, Deliotte,
Capmemini, ATOS Origin, Amdocs etc.
Generate & visualize reports of new recruitments using:
a) Bar Chart
b) Pie Chart
c) Customize Pie Chart
d) Doughnut Chart
Compare the new recruitments in IBM & Amdocs using visualization."""

# Recruitment Data Visualization using Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("recruitment_data.csv")

# a) Bar Chart
plt.figure()
plt.bar(df['Company'], df['Recruitments'])
plt.title("Recruitments by Company")
plt.xlabel("Company")
plt.ylabel("Number of Recruitments")
plt.xticks(rotation=45)
plt.show()

# b) Pie Chart
plt.figure()
plt.pie(df['Recruitments'], labels=df['Company'], autopct='%1.1f%%')
plt.title("Recruitment Distribution")
plt.show()

# c) Customized Pie Chart
plt.figure()
colors = ['gold', 'lightcoral', 'lightskyblue', 'lightgreen', 'pink', 'orange', 'cyan', 'violet']
explode = [0.1 if x == max(df['Recruitments']) else 0 for x in df['Recruitments']]

plt.pie(df['Recruitments'], labels=df['Company'], autopct='%1.1f%%',
        colors=colors, explode=explode, shadow=True, startangle=140)
plt.title("Customized Recruitment Pie Chart")
plt.show()

# d) Doughnut Chart
plt.figure()
plt.pie(df['Recruitments'], labels=df['Company'], autopct='%1.1f%%')
centre_circle = plt.Circle((0,0),0.70,fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)
plt.title("Doughnut Chart")
plt.show()

# e) Compare IBM & Amdocs
ibm = df[df['Company'] == 'IBM']['Recruitments'].values[0]
amdocs = df[df['Company'] == 'Amdocs']['Recruitments'].values[0]

plt.figure()
plt.bar(['IBM', 'Amdocs'], [ibm, amdocs])
plt.title("IBM vs Amdocs Recruitment Comparison")
plt.ylabel("Recruitments")
plt.show()