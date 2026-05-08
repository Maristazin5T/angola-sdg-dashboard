import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('dataset.csv')
data = data.dropna()

print(data.describe())

gender = data['gender'].value_counts()
gender.plot(kind='bar')

plt.title('Gender Distribution')
plt.savefig('output.png')

print("Maior grupo:", gender.idxmax())
