import pandas as pd

# load the raw data
df = pd.read_csv("raw_data.csv")

print("Before cleaning:", df.shape)
print(df.isnull().sum())

# --- fill missing values ---
# numeric columns - use median
df["Qty"] = df["Qty"].fillna(df["Qty"].median())
df["Value"] = df["Value"].fillna(df["Value"].median())

# categorical columns - use mode
df["Status"] = df["Status"].fillna(df["Status"].mode()[0])
df["City"] = df["City"].fillna(df["City"].mode()[0])

# --- remove duplicates ---
import sys
print(sys.executable)
df = df.drop_duplicates()
df = df.drop_duplicates(subset="Order_ID", keep="first")

# --- clean text columns (remove extra spaces, fix casing) ---
df["Product"] = df["Product"].str.strip().str.title()
df["Status"] = df["Status"].str.strip().str.title()
df["City"] = df["City"].str.strip().str.title()

# city names had a lot of variants, mapping them to one name
city_fix = {
    "Bangalore": "Bengaluru",
    "Blr": "Bengaluru",
    "Bangaluru": "Bengaluru",
    "Pondicherry": "Puducherry"
}
df["City"] = df["City"].replace(city_fix)

# --- fix dates (different formats -> YYYY-MM-DD) ---
def fix_date(d):
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m-%d-%Y", "%d-%b-%Y"):
        try:
            return pd.to_datetime(d, format=fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return None

df["Order_Date"] = df["Order_Date"].apply(fix_date)

# --- fix numbers ---
df["Value"] = df["Value"].round(2)
df["Qty"] = df["Qty"].astype(int)

# --- final check (project 2 requirement) ---
print("\nDuplicate IDs left:", df["Order_ID"].duplicated().sum())
print("Bad dates left:", df["Order_Date"].isnull().sum())

print("\nAfter cleaning:", df.shape)
df.to_csv("cleaned_data.csv", index=False)
print("Done -> cleaned_data.csv")
