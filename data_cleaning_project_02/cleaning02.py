import pandas as pd
# load data
df = pd.read_csv("ecommerce_orders.csv")
print("5 dong dau")
print(df.head())
print("\n kich thuoc data")
print(f"so dong: {df.shape[0]}")
print(f"so cot: {df.shape[1]}")
# kiem tra tong quan
print("\n thong tin tong quan")
print(df.info())
print("\n thong ke so lieu")
print(df.describe())

# xoa trung lap
print("\n kiem tra trung lap")
print(f"so dong trung: {df.duplicated().sum()}")
df = df.drop_duplicates()
print(f"sau khi xoa trung lap, so dong con lai: {df.shape[0]}")

# kiem tra null
print("\n gia tri null tung cot")
print(df.isnull().sum())
#-> cot string xoa dong bi null
df = df.dropna(subset=['Order Date','Customer Name','Product'])
# -> cot so bang gia tri trung binh 
df['Price'] = df['Price'].fillna(df['Price'].mean())
df['Shipping Fee'] = df['Shipping Fee'].fillna(df['Shipping Fee'].mean())
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())
print("\n sau khi xu ly null")
print(df.isnull().sum())
print(f"so dong con lai: {df.shape[0]}")
# loc du lieu bat thuong
print("\n truoc khi loc")
print(f"so dong: {df.shape[0]}")
print(f"Price nho nhat: {df['Price'].min()}")
print(f"Quantity nho nhat: {df['Quantity'].min()}")
# loc bo gia tri bat thuong
df = df[df['Price']>0]
df = df[df['Quantity']>0]
print("\n sau khi loc")
print(f"so dong con lai: {df.shape[0]}")
print(f"Price nho nhat: {df['Price'].min()}")
print(f"Quantity nho nhat: {df['Quantity'].min()}")

# fomat date
print("\n truoc khi fomat")
print(df['Order Date'].dtype)
#  chuyen sang datetime
df['Order Date'] = pd.to_datetime(df['Order Date'],format='mixed', dayfirst=True)
# tach cot ngay, thang, nam
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Day'] = df['Order Date'].dt.day
print("\n sau khi fomat")
print(df['Order Date'].dtype)
print(df[['Order Date','Year','Month','Day']].head())

# doi ten cot
print("\n truoc khi toi ten")
print(df.columns.tolist())
df.columns = df.columns.str.replace(" ","_")

print("\n sau khi doi ten")
print(df.columns.tolist())
# luu file sach
df.to_csv("ecommerce_orders_cleaned.csv", index=False)
print("\n tong ket ket cleaning")
print(f"du lieu ban dau: 12 dong")
print(f"du lieu sau clean: {df.shape[0]} dong")
print(f"so cot hien tai: {df.shape[1]}")
print(df.columns.tolist())
print("\n 5 dong cuoi")
print(df.head())
print("\n da luu file thanh cong! ")