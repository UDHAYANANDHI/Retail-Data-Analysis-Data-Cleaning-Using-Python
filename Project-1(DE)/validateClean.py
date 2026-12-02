import pandas as pd
df = pd.read_csv("output/cleaned_sales.csv")

#printing the number of missing values in each column
print("\n Number  of missing values in each column: \n")
print(df.isnull().sum())


#printing the number of duplicate rows in the dataset
print("\n Number of duplicate rows in the dataset: \n")
print(df.duplicated().sum())