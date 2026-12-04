# 1. filling feels most ambiguous because you dont know how important the information missing is.
# 2. 
# 3. Some of the quantities were super high and that not all of the data formats were consistent with eachother. Also missing values were found.
#Exercise 1
import pandas as pd


df = pd.read_csv('data/messy_sales.csv')
df.info()
print(df.isnull().sum())

#Exercise 2

df.columns = df.columns.str.lower().str.replace(' ', '_')
print(df.columns.tolist())

#Exercise 3

print("Shape preclening:", df.shape)

df= df.dropna(subset=['order_id', 'order_date'])
df['unit_price'] = (df['unit_price'].astype(str).str.replace('$', '', regex=False).str.replace(',', '', regex=False))
df['unit_price'] = pd.to_numeric(df['unit_price'], errors='coerce')
df['quantity_sold'] = pd.to_numeric(df['quantity_sold'], errors='coerce')

df['unit_price'] = df['unit_price'].fillna(df['unit_price'].mean())
df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean())

print("Shape postcleaning:", df.shape)
print(df.isnull().sum())

#Exercise 4

df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

print("Dates converted Native:", df['order_date'].isnull().sum())

df = df.dropna(subset=['order_date'])
df['unit_price'] = df['unit_price'].astype(float)
df['quantity_sold'] = df['quantity_sold'].astype(float)
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)

print(df.dtypes)

#Exercise 5

print("Duplicate row:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after dropping duplicates:", df.shape)

#Exercise 6

print(df.describe())

df = df[df['quantity_sold'] != 9999]

print("Shape after removing outliers:", df.shape)

#Exercise 7
df.to_csv('data/clean_sales.csv', index=False)

check = pd.read_csv('data/clean_sales.csv')

check.info()
check = pd.read_csv('data/clean_sales.csv', parse_dates = ['order_date'])
check.info()
