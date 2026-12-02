#importing Libraries to inspect the data
import pandas as pd

#loading and naming the dataset as ds
ds = pd.read_excel("Online-Retail.xlsx")

#printing first five records of the dataset
#print("\n First five records of the dataset: \n")
#print(ds.head())

#dataset dimensions
#print("\n Dataset DImensions: \n")
#print(ds.shape)

#information about the dataset
#print("\n Dataset Information: \n")
#print(ds.info())


#printing the number of missing values in each column
#print("\n Number  of missing values in each column: \n")
#print(ds.isnull().sum())


#printing the number of duplicate rows in the dataset
#print("\n Number of duplicate rows in the dataset: \n")
#print(ds.duplicated().sum())

#printing the rows with missing customer id
#print("\n Rows with missing customer id: \n")
#print(ds[ds["CustomerID"].isnull()].head(10))

#printing the rows with missing description
#print("\n Rows with missing description: \n")
#print(ds[ds["Description"].isnull()].head(10))

#duplicate records in the dataset
#print("\n sample duplicate records")
#print(ds[ds.duplicated(keep=False)].head(10))

#inspecting cancellation invoices
#print("\n sample cancellation invoices")
#print(ds[ds["InvoiceNo"].astype(str).str.startswith("C")].head(10))


#inspecting the negative quantity records
#print("\n sample negative quantity records")
#print(ds[ds["Quantity"] < 0].head(10))



# Investigate missing CustomerIDs
# missing_customers = ds[ds["CustomerID"].isna()]

# print("\n--- MISSING CUSTOMER SUMMARY ---")
# print("Total missing CustomerIDs:", len(missing_customers))
# print("Unique invoices:", missing_customers["InvoiceNo"].nunique())

# # Inspect actual duplicate groups
# duplicates = ds[ds.duplicated(keep=False)]

# print("\n--- ACTUAL DUPLICATE GROUPS ---")
# print(
#     duplicates.sort_values(
#         "InvoiceNo",
#         key=lambda column: column.astype(str)
#     )
#     .head(20)
#     .to_string(index=False)
# )

# # Compare cancellation invoices and negative quantities
# cancellations = ds[
#     ds["InvoiceNo"].astype(str).str.startswith("C")
# ]

# negative_quantity = ds[ds["Quantity"] < 0]

# print("\n--- CANCELLATION ANALYSIS ---")
# print("Cancellation invoice rows:", len(cancellations))
# print("Negative quantity rows:", len(negative_quantity))
# print(
#     "Negative quantity rows without C invoice:",
#     len(negative_quantity[
#         ~negative_quantity["InvoiceNo"].astype(str).str.startswith("C")
#     ])
# )



# Find negative quantities without cancellation invoice prefix

unusual_negatives = ds[
    (ds["Quantity"] < 0) &
    (~ds["InvoiceNo"].astype(str).str.startswith("C"))
]

# print("\n--- NEGATIVE QUANTITIES WITHOUT CANCELLATION PREFIX ---")

# print(
#     unusual_negatives[
#         ["InvoiceNo", "StockCode", "Description",
#          "Quantity", "InvoiceDate", "UnitPrice", "CustomerID"]
#     ].head(20).to_string(index=False)
# )

# print("\n--- SUMMARY OF THESE RECORDS ---")

# print("Unique invoice numbers:",
#       unusual_negatives["InvoiceNo"].nunique())

# print("Unique products:",
#       unusual_negatives["StockCode"].nunique())

# print("Countries:")
# print(unusual_negatives["Country"].value_counts().head(10))


# print("\n--- FULL PROFILE OF UNUSUAL NEGATIVE RECORDS ---")

# print("Total records:", len(unusual_negatives))

# print("\nMissing values:")
# print(unusual_negatives.isnull().sum())

# print("\nZero unit prices:",
#       (unusual_negatives["UnitPrice"] == 0).sum())

# print("\nNon-zero unit prices:",
#       (unusual_negatives["UnitPrice"] != 0).sum())

# print("\nQuantity distribution:")
# print(unusual_negatives["Quantity"].describe())

# print("\nInvoice number examples:")
# print(unusual_negatives["InvoiceNo"].unique()[:20])

# print("\nProduct code frequency:")
# print(unusual_negatives["StockCode"].value_counts().head(15))


# print("\n--- DESCRIPTIONS IN UNUSUAL RECORDS ---")

# print(
#     unusual_negatives["Description"]
#     .value_counts(dropna=False)
# )

# print("\n--- DATE RANGE ---")

# print("First date:", unusual_negatives["InvoiceDate"].min())
# print("Last date:", unusual_negatives["InvoiceDate"].max())

# print("\n--- QUANTITY VALUES ---")
# print(unusual_negatives["Quantity"].value_counts().head(15))


print("\n--- UNUSUAL RECORDS BY MONTH ---")

unusual_negatives["Month"] = unusual_negatives["InvoiceDate"].dt.to_period("M")

print(unusual_negatives["Month"].value_counts().sort_index())


print("\n--- NON-MISSING DESCRIPTIONS ---")

print(
    unusual_negatives["Description"]
    .dropna()
    .value_counts()
    .to_string()
)



print("\n--- FULL DATASET DATE RANGE ---")

print("First date:", ds["InvoiceDate"].min())
print("Last date:", ds["InvoiceDate"].max())