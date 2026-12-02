import pandas as pd
from pathlib import Path


#load the raw dataset

ds = pd.read_excel("Online-Retail.xlsx")
print("\n Original Raw Records: ", len(ds))


#1) Removing duplicate records

duplicates = ds[ds.duplicated()].copy()
ds = ds.drop_duplicates().copy()
print("\n Removed duplicates: ", len(duplicates))
print("\n Records after removing duplicates: ", len(ds))


#2) Separate cancellation invoices

cancellations = ds[ds["InvoiceNo"].astype(str).str.startswith("C")].copy()
ds = ds[~ds["InvoiceNo"].astype(str).str.startswith("C")].copy()
print("\n Removed cancellation invoices: ", len(cancellations))


#3) Quarantine unusual records

unusual_mask = (
    (ds["Quantity"] < 0) &
    (ds["UnitPrice"] == 0) &
    (ds["CustomerID"].isna())
)
quarantine = ds[unusual_mask].copy()

ds = ds[~unusual_mask].copy()
print("\n Quarantined unusual records: ", len(quarantine))


#4) remove records with missing data
missing_data  = ds[ds["CustomerID"].isna() | ds["Description"].isna()].copy()

ds = ds.dropna(
    subset=["CustomerID", "Description"]
).copy()

print("\n Removed records with missing data: ", len(missing_data))


#5)Remove invalid sales values

invalid = ds[
    (ds["Quantity"] <= 0) &
    (ds["UnitPrice"] <= 0)
].copy()

ds = ds[
    (ds["Quantity"] > 0) &
    (ds["UnitPrice"] > 0)
].copy()

print("\n Removed invalid sales values: ", len(invalid))

#6)creating revenue column
ds["Revenue"] = ds["Quantity"] * ds["UnitPrice"]


#7) save outputs

output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

ds.to_csv(output_dir / "cleaned_sales.csv", index=False)

cancellations.to_csv(
    output_dir / "cancellations.csv",
    index=False
)

quarantine.to_csv(
    output_dir / "quarantined_records.csv",
    index=False
)

duplicates.to_csv(
    output_dir / "duplicates_removed.csv",
    index=False
)

missing_data.to_csv(
    output_dir / "missing_data_records.csv",
    index=False
)

invalid.to_csv(
    output_dir / "invalid_sales_records.csv",
    index=False
)

#9. FINAL SUMMARY


print("\n--- CLEANING COMPLETE ---")

print("Final clean sales records:", len(ds))
print("Final clean sales columns:", len(ds.columns))

print("Cleaned sales saved.")
print("All outputs saved in the output folder.")