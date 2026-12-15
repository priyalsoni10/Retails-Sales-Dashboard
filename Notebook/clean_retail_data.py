import pandas as pd
# Load data
input_file = r"D:\Python DataAnalysisProject\PandasLearning\Data\RawData\retail_sales_dirty.csv"
# Read data
df = pd.read_csv(input_file)
print('Data load successfully')
print('Rows and Column:',df.shape)
print('First Five rows\n',df.head(5))
print('---------------------------------------------------------------')
# Duplicates identify
duplicate_counts = df.duplicated().sum()
print("Duplicated value:",duplicate_counts)
# Remove duplicates
df = df.drop_duplicates()
print('Duplicate rows remove successfully')
print('After removing duplicate rows:',df.shape[0])
print('---------------------------------------------------------------')
# product names ke start or end spaces remove 
df['Product'] = df['Product'].str.strip()
print('Product column cleaned successfully')
print('---------------------------------------------------------------')
# Category names ko consistent format mein convert kar rahe hain
# Example: "electronics", "ELECTRONICS" → "Electronics"
df['Category'] = df['Category'].str.strip().str.title()
print('Category Column normalized successfully')
print('---------------------------------------------------------------')
# Mixed date formats ko pandas datetime format mein convert kar rahe hain
# dayfirst=True ka matlab hai ki date mein pehle day hai
df['Order_Date'] = pd.to_datetime(
    df['Order_Date'],
    format = 'mixed',
    dayfirst = True

)
print('Order_Date converted to datetime successfully')
print('---------------------------------------------------------------')
# Age column ki basic statistics dekh rahe hain
print(df["Age"].describe())

# Sabse badi Age values dekh rahe hain
print("\nHighest Age values:")
print(df["Age"].sort_values(ascending=False).head(10))
print('---------------------------------------------------------------')

# Age column mein invalid value ko handle karna
invalid_age_count = (df['Age']>60).sum()
print('Invalid age:',invalid_age_count)
# 60 se greater Age ko invalid maan kar missing value bana rahe hain
df.loc[df['Age']>60,'Age']= pd.NA
# Fill with median
df['Age'] = df['Age'].fillna(df['Age'].median())
print("Invalid Age values cleaned successfully")
print('---------------------------------------------------------------')

# Quantity ki basic statistics dekh rahe 
# Quanrtity statistics
print("\nQuantity Statistics:")
print(df['Quantity'].describe())
# Quantity ki smallest values dekh rahe hain
print('\nLowest Quantity values:')
print(df['Quantity'].sort_values().head())
print('---------------------------------------------------------------')

# Check kar rahe hain ki negative Quantity kitni hain
invalid_quantity_count = (df['Quantity']<0).sum()
print('Invalid quantity count',invalid_quantity_count)
df.loc[df['Quantity']<0,'Quantity'] = pd.NA
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())
print('Invalid Quantity cleaned successfully')
print('---------------------------------------------------------------')

print("Rating Satatistics:\n")
print(df['Rating'].describe())
invalid_rating_count = (df['Rating']>5).sum()
print('Invalid Rating Count',invalid_rating_count)
print('Invalid Rating values\n')
print(df.loc[df['Rating']>5,'Rating'])
print('---------------------------------------------------------------')

# Rating column mein invalid value ko handle karna
df.loc[df['Rating']>5] = pd.NA
df['Rating'] = df['Rating'].fillna(df['Rating'].median())
print("Invalid Rating values cleaned successfully")
# print('-'*63)
print('---------------------------------------------------------------')

# Customer_Name column ko inspect karna
print('Missing Customer Name')
print(df['Customer_Name'].isna().sum())
print('Unique Customer Name')
print(df['Customer_Name'].unique())
print('---------------------------------------------------------------')

# Customer_Name mein missing values ki exact rows dekhna
print("\nRows with missing Customer_Name:")
print(df.loc[df["Customer_Name"].isna(), ["Order_ID", "Customer_ID", "Customer_Name"]])
# Incomplete row ko inspect karna

# Jis row mein Order_ID missing hai, uski complete details dekh rahe hain
print("\nIncomplete rows")
print(df.loc[df["Order_ID"].isna()])
print('---------------------------------------------------------------')

# Incomplete order records ko remove karna
incomplete_order_info = df['Order_ID'].isna().sum()
print('Incomplete Order Information:',incomplete_order_info)
# Jis row mein Order_ID missing hai,
# usse incomplete order record maan kar remove kar rahe hain
df = df.dropna(subset =['Order_ID'])
print("Incomplete order records removed successfully!")
print("rows after removing incomplete record",df.shape[0])
print('---------------------------------------------------------------')

# Missing Customer_Name wale valid record ko inspect karna
print('Valid record with missing customer name')
print(df.loc[df['Customer_Name'].isna(),:])
print('---------------------------------------------------------------')

#  Missing Customer_Name ko handle karna
missing_customer_Name = df['Customer_Name'].isna().sum()
print('Missing customer name',missing_customer_Name)
# df['Customer_Name'] = df['Customer_Name'].fillna('Unknown')
# Missing Customer_Name ko "Unknown" se replace kar rahe hain.
# :->sare rows,df.loc->[rows,column]
df.loc[:, 'Customer_Name'] = df['Customer_Name'].fillna('Unknown')


print("Missing Customer_Name handled successfully")
print('---------------------------------------------------------------')
# Har column mein kitni missing values hain, ye check kar rahe hain
missing_value = df.isna().sum()
print("Missing Value\n",missing_value)
# Missing Unit_Price ko inspect karna
print('Missing Unit Price')
print(df.loc[df['Unit_Price'].isna(),:]) # : iska mtlb h saaare column select kro
print(df.loc[df['Unit_Price'].isna(),
             ['Order_ID','Product','Quantity','Unit_Price','Discount','Sales']])
print('---------------------------------------------------------------')

# Sales aur Unit_Price ka formula verify karna
check_df = df.loc[
    df['Unit_Price'].notna(),['Quantity','Unit_Price','Discount','Sales']
].head().copy()

# Discount ke baad expected sales calculation
check_df['Calculated_Sales'] = (
    check_df['Quantity']*check_df['Unit_Price']*(1-check_df['Discount']/100)
)
print("Formula verification")
print(check_df)
print('---------------------------------------------------------------')

# Recover missing unit price
missing_unit_price = df['Unit_Price'].isna()
# verify sales formula ko reverse krke missing unit price calculate
# Sales = Quantity × Unit_Price × (1 - Discount/100)
df.loc[missing_unit_price,'Unit_Price']= ( 
    df.loc[missing_unit_price,'Sales']/
    (
        df.loc[missing_unit_price,'Quantity'] * (1-df.loc[missing_unit_price,'Discount']/100)
))
print('Missing Unit Price recovered successfully')

print('Missing unit price after recovery')
print(df['Unit_Price'].isna().sum())
print('Recovered record:')
print(
    df.loc[
        df['Order_ID'] == 1041,['Order_ID','Product', 'Quantity','Unit_Price','Discount','Sales']
    ]
)

    
print('---------------------------------------------------------------')

#  Final Missing-Value Check
missing_value = df.isna().sum()
print('Missing value')
print(missing_value)
print('---------------------------------------------------------------')

#  Cleaned Data ko CSV file mein save karna


# Cleaned CSV file ka output path.
# Ye file CleanedData folder ke andar save hogi.
output_file = r"D:\Python DataAnalysisProject\PandasLearning\Data\CleanedData\retail_sales_cleaned1.csv"

# Cleaned DataFrame ko CSV file mein save kar rahe hain.
# index=False ka matlab hai DataFrame ka index alag column ke roop mein save nahi hoga.
df.to_csv(output_file, index=False)

print("---------------------------------------------------------------")
print("Cleaned data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", df.shape)
print("---------------------------------------------------------------")

#  Saved CSV ki Final Validation
# Abhi jo cleaned CSV save ki hai,
# usi file ko dobara read kar rahe hain.
final_df = pd.read_csv(output_file)

print("---------------------------------------------------------------")
print("Final CSV Validation")

# Saved file ka rows aur columns count check kar rahe hain.
print("Final dataset shape:", final_df.shape)

# Check kar rahe hain ki saved CSV mein koi missing value toh nahi hai.
print("\nMissing values in saved CSV:")
print(final_df.isna().sum())

# Saved CSV ke first 5 records check kar rahe hain.
print("\nFirst 5 records:")
print(final_df.head())
print("---------------------------------------------------------------")
# Saved CSV se aane wali Order_Date ko
# proper datetime format mein convert kar rahe hain.
final_df["Order_Date"] = pd.to_datetime(
    final_df["Order_Date"],
    format="mixed"
)

print("Order_Date converted to datetime successfully!")

# Check kar rahe hain ki Order_Date ka data type kya hai.
print("Order_Date data type:", final_df["Order_Date"].dtype)

print("---------------------------------------------------------------")
# Saved cleaned CSV ke columns ka data type check kar rahe hain.
print("Final Data Types:")
print(final_df.dtypes)

print("---------------------------------------------------------------")

# Order id ko integer me convert krenge
final_df['Order_ID'] = final_df['Order_ID'].astype('int64')
print('Order Id convert to integer successfully')
print('Order Id',final_df['Order_ID'].dtype)
print("---------------------------------------------------------------")

# Age datatype  convert to integer
final_df["Age"] = final_df["Age"].astype("int64")

print("Age converted to integer successfully!")

# Data type verify kar rahe hain.
print("Age data type:", final_df["Age"].dtype)

print("---------------------------------------------------------------")

# Quantity convert to integer
final_df["Quantity"] = final_df["Quantity"].astype("int64")

print("Quantity converted to integer successfully!")

# Data type verify kar rahe hain.
print("Quantity data type:", final_df["Quantity"].dtype)

print("---------------------------------------------------------------")

# Discount percentage whole number me h isleye integer me convert krengee
final_df["Discount"] = final_df["Discount"].astype("int64")

print("Discount converted to integer successfully!")

# Data type verify kar rahe hain.
print("Discount data type:", final_df["Discount"].dtype)

print("---------------------------------------------------------------")

#  Pehle Sales ka current data type check kar rahe hain.
print("Sales data type:", final_df["Sales"].dtype)

# Sales ke kuch sample values dekh rahe hain.
print("\nSample Sales values:")
print(final_df["Sales"].head())

print("---------------------------------------------------------------")

# Pehle Unit_Price ka current data type check kar rahe hain.
print("Unit_Price data type:", final_df["Unit_Price"].dtype)

# Unit_Price ki kuch sample values dekh rahe hain.
print("\nSample Unit_Price values:")
print(final_df["Unit_Price"].head())

print("---------------------------------------------------------------")

# Rating ka current data type check kar rahe hain.
print("Rating data type:", final_df["Rating"].dtype)

# Rating ki kuch sample values dekh rahe hain.
print("\nSample Rating values:")
print(final_df["Rating"].head())

print("---------------------------------------------------------------")


# Poore DataFrame ke data types ek baar check kar rahe hain.
print("Final Data Types:")
print(final_df.dtypes)

print("---------------------------------------------------------------")

# ---------------------------------------------------------
# STEP 28: Final Data Validation
# ---------------------------------------------------------

# Final dataset ki rows aur columns check kar rahe hain.
print("Final dataset shape:", final_df.shape)

# Check kar rahe hain ki kisi bhi column mein missing value to nahi hai.
print("\nMissing values:")
print(final_df.isna().sum())

# Final data types check kar rahe hain.
print("\nFinal data types:")
print(final_df.dtypes)

print("---------------------------------------------------------------")

# Final cleaned DataFrame ko CSV file mein save kar rahe hain.
# index=False ka matlab hai ki pandas extra index column create nahi karega.
final_df.to_csv(output_file, index=False)

print("Final cleaned data saved successfully!")
print("Output file:", output_file)
print("Final dataset shape:", final_df.shape)

print("---------------------------------------------------------------")

# ---------------------------------------------------------
# STEP 30: Saved CSV ki Final Verification
# ---------------------------------------------------------

# Saved CSV ko dobara read kar rahe hain.
verified_df = pd.read_csv(output_file)

# Order_Date ko dobara datetime mein convert kar rahe hain,
# kyunki CSV se read karne par date normally object/string ban sakti hai.
verified_df["Order_Date"] = pd.to_datetime(
    verified_df["Order_Date"],
    format="mixed"
)

print("Saved CSV verified successfully!")

# Dataset shape check kar rahe hain.
print("\nVerified dataset shape:", verified_df.shape)

# Missing values check kar rahe hain.
print("\nMissing values:")
print(verified_df.isna().sum())

# Data types check kar rahe hain.
print("\nVerified data types:")
print(verified_df.dtypes)

print("---------------------------------------------------------------")







