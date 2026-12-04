import pandas as pd

df = pd.read_csv("data/capstone_data.csv")
#loading the data from the CSV file

print(df.head())  #displays first 5 rows

print(df.shape) #displays the number of rows and columns

print(df.info()) #displays the summary of the dataframe including data types and non-null values

print(df.isnull().sum()) #displays the number of missing values in each column

print(df.describe()) #displays descriptive statistics for numerical columns
