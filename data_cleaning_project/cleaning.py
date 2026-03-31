import pandas as pd

# =====================
# BƯỚC 2: LOAD DỮ LIỆU
# =====================
df = pd.read_csv("sales.csv")

print("=== 5 DÒNG ĐẦU ===")
print(df.head())

print("\n=== KÍCH THƯỚC DỮ LIỆU ===")
print(f"Số dòng: {df.shape[0]}")
print(f"Số cột: {df.shape[1]}")

# ========================
# BƯỚC 3: KIỂM TRA TỔNG QUAN
# ========================
print("\n=== THÔNG TIN TỔNG QUAN ===")
print(df.info())

print("\n=== THỐNG KÊ SỐ LIỆU ===")
print(df.describe())

# ========================
# BƯỚC 4: KIỂM TRA NULL
# ========================
print("\n=== SỐ GIÁ TRỊ NULL TỪNG CỘT ===")
print(df.isnull().sum())

# Xử lý NULL từng cột
# Cột số → thay bằng trung bình
df['Sales'] = df['Sales'].fillna(df['Sales'].mean())
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())

# Cột string → xóa dòng bị NULL
df = df.dropna(subset=['Order Date', 'Customer', 'Product'])

print("\n=== SAU KHI XỬ LÝ NULL ===")
print(df.isnull().sum())
print(f"Số dòng còn lại: {df.shape[0]}")
# ========================
# BƯỚC 5: XÓA DUPLICATE
# ========================
print("\n=== KIỂM TRA TRÙNG LẶP ===")
print(f"Số dòng trùng: {df.duplicated().sum()}")

df = df.drop_duplicates()

print(f"Sau khi xóa duplicate, số dòng còn lại: {df.shape[0]}")

# ========================
# BƯỚC 6: FORMAT DATE
# ========================
print("\n=== TRƯỚC KHI FORMAT ===")
print(df['Order Date'].dtype)

# Chuyển sang datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Tách thêm cột Year và Month
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

print("\n=== SAU KHI FORMAT ===")
print(df['Order Date'].dtype)
print(df[['Order Date', 'Year', 'Month']].head())
# ========================
# BƯỚC 7: LỌC DỮ LIỆU BẤT THƯỜNG
# ========================
print("\n=== TRƯỚC KHI LỌC ===")
print(f"Số dòng: {df.shape[0]}")
print(f"Sales nhỏ nhất: {df['Sales'].min()}")
print(f"Quantity nhỏ nhất: {df['Quantity'].min()}")

# Lọc bỏ giá trị bất thường
df = df[df['Sales'] > 0]
df = df[df['Quantity'] > 0]

print("\n=== SAU KHI LỌC ===")
print(f"Số dòng còn lại: {df.shape[0]}")
print(f"Sales nhỏ nhất: {df['Sales'].min()}")
print(f"Quantity nhỏ nhất: {df['Quantity'].min()}")
# ========================
# BƯỚC 8: ĐỔI TÊN CỘT
# ========================
print("\n=== TRƯỚC KHI ĐỔI TÊN ===")
print(df.columns.tolist())

df.columns = df.columns.str.replace(" ", "_")

print("\n=== SAU KHI ĐỔI TÊN ===")
print(df.columns.tolist())
# ========================
# BƯỚC 9: LƯU FILE SẠCH
# ========================
df.to_csv("sales_cleaned.csv", index=False)

print("\n=== TỔNG KẾT CLEANING ===")
print(f"Dữ liệu ban đầu:    10 dòng")
print(f"Dữ liệu sau clean:  {df.shape[0]} dòng")
print(f"Số cột hiện tại:    {df.shape[1]}")
print("\nTên cột:")
print(df.columns.tolist())
print("\n5 dòng cuối cùng:")
print(df.head())
print("\n✅ Đã lưu file sales_cleaned.csv thành công!")