
import pandas as pd
import matplotlib.pyplot as plt

# Load the data from the CSV file
df = pd.read_csv("data/capstone_finance.csv")
#loading the data from the CSV file

print(df.head())  #displays first 5 rows

print(df.shape) #displays the number of rows and columns

print(df.info()) #displays the summary of the dataframe including data types and non-null values

print(df.isnull().sum()) #displays the number of missing values in each column

print(df.describe()) #displays descriptive statistics for numerical columns


#Cleaning the data starts here

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
#cleans up columns and makes them lowercase with underscores instead of spaces

text_columns = ["industry", "region", "loan_status"]
#This removes whitespace from text columns and converts them to lowercase

for col in text_columns:
    df[col] = df[col].str.strip()

df["industry"] = df["industry"].str.title() #Capitalizes the first letter of each word in the industry column
df["region"] = df["region"].str.title() #Capitalizes the first letter of each word in the region column
df["loan_status"] = df["loan_status"].str.title() #Capitalizes the first letter of each word in the loan_status column

#Converting date columns to the actual datetime format
df["application_date"] = pd.to_datetime(df["application_date"], errors='coerce')

#Converting numerical columns to the actual numeric format
numerical_columns = ["loan_amount", "interest_rate", "term_months", "credit_score", "employees", "profit"]

for col in numerical_columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')

#Remove duplicate rows
duplicates = df.duplicated().sum()
print(f"Number of duplicate rows: {duplicates}")

#now we will remove the duplicates
df = df.drop_duplicates()

#Check dataset after cleaning
print(f"Dataset shape after cleaning: {df.shape}")

#Save the cleaned dataset into a new CSV file
df.to_csv("data/cleaned_capstone_data.csv", index=False)

#Business questions

#1. How long do the small businesses have to pay back their loans on average?
average_term = df["term_months"].mean() #finds the average term in months
shortest_term = df["term_months"].min() #finds the shortest term in months
longest_term = df["term_months"].max() #finds the longest term in months
print(f"Average loan term: {average_term:.2f} months")
print(f"Shortest loan term: {shortest_term} months")
print(f"Longest loan term: {longest_term} months")

#2. What interest rates are being offered to the small businesses?
average_rate = df["interest_rate"].mean() #finds the average interest rate
lowest_rate = df["interest_rate"].min() #finds the lowest interest rate
highest_rate = df["interest_rate"].max() #finds the highest interest rate
print(f"Average interest rate: {average_rate:.2f}%")
print(f"Lowest interest rate: {lowest_rate:.2f}%")
print(f"Highest interest rate: {highest_rate:.2f}%")

#3. What standards or requirements do the small businesses have to meet in order to qualify for a loan?
print("Small businesses must meet the following requirements to qualify for a loan:")
print(df["industry"].value_counts()) #counts loans by industry
print(df["credit_score"].describe()) #checks borrowers cred score statistics
print(df["employees"].describe()) #checks borrowers # of employees statisitcs

#Charts 

#Chart #1 Loan repayments

df["term_months"].value_counts().sort_index().plot(kind='bar', color='green')
plt.title("Loan Repayment Terms")
plt.xlabel("Term (Months)")
plt.ylabel("Number of Loans")
plt.tight_layout()

plt.savefig("graphs/loan_repayment_terms.png")
plt.close()

#Chart #2 Interest rates

df["interest_rate"].plot(kind='hist',bins=10, color='green', edgecolor ='yellow')
plt.title("Interest Rate Distribution")
plt.xlabel("Interest Rate (%)")
plt.ylabel("Number of Loans")
plt.tight_layout()

plt.savefig("graphs/interest_rate_distribution.png")
plt.close()

#Chart #3 Loan Status

df["industry"].value_counts().plot(kind='bar', color='green')
plt.title("Loan Status by Industry")
plt.xlabel("industry")
plt.ylabel("Number of Loans")
plt.tight_layout()

plt.savefig("graphs/loan_status_by_industry.png")
plt.close()
