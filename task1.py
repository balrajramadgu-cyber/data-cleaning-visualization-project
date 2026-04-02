import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

file_path = r"D:\Movies\Downloads\student_dataset_uncleaned.csv"
data = pd.read_csv(file_path)

print("Original Data:\n", data.head())

print("\nMissing Values:\n", data.isnull().sum())

data['Age'] = data['Age'].fillna(data['Age'].mean())
data['Marks'] = data['Marks'].fillna(data['Marks'].mean())
data['Attendance (%)'] = data['Attendance (%)'].fillna(data['Attendance (%)'].mean())

data['Gender'] = data['Gender'].fillna(data['Gender'].mode()[0])
data['Course'] = data['Course'].fillna(data['Course'].mode()[0])
data['City'] = data['City'].fillna(data['City'].mode()[0])
data['Name'] = data['Name'].fillna("Unknown")

data = data.drop_duplicates()

data['Name'] = data['Name'].str.strip().str.title()
data['City'] = data['City'].str.strip().str.title()

data['City'] = data['City'].replace({'Hyd': 'Hyderabad'})

data.loc[data['Marks'] > 100, 'Marks'] = data['Marks'].median()

cleaned_path = r"D:\Movies\Downloads\cleaned_student_dataset.csv"
data.to_csv(cleaned_path, index=False)

print("\nCleaned data saved at:", cleaned_path)

plt.figure()
sns.histplot(data['Marks'], kde=True)
plt.title("Marks Distribution")
plt.show()

plt.figure()
sns.countplot(x='Course', data=data)
plt.title("Students per Course")
plt.show()

plt.figure()
sns.scatterplot(x='Attendance (%)', y='Marks', data=data)
plt.title("Attendance vs Marks")
plt.show()

print("\nAverage Marks:", data['Marks'].mean())
print("Highest Marks:", data['Marks'].max())
print("Lowest Marks:", data['Marks'].min())
print("Most Common Course:", data['Course'].mode()[0])