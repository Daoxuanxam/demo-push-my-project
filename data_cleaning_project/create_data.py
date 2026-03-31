import pandas as pd
import numpy as np

data = {
    'Order ID':    [1001, 1002, 1003, 1003, 1004, 1005, 1006, 1007, 1008, 1009],
    'Order Date':  ['2024-01-05', '2024-02-10', '2024-03-15', '2024-03-15',
                    '2024-04-20', None, '2024-06-01', '2024-07-08', '2024-08-19', '2024-09-30'],
    'Customer':    ['An', 'Binh', 'Cuong', 'Cuong', 'Dung', 'Em', None, 'Giang', 'Hung', 'Lan'],
    'Product':     ['Laptop', 'Mouse', 'Keyboard', 'Keyboard', 'Monitor',
                    'Laptop', 'Mouse', 'Keyboard', None, 'Monitor'],
    'Sales':       [1500, 25, 75, 75, 300, -50, 20, 0, 450, None],
    'Quantity':    [1, 2, 1, 1, 3, 1, 5, 0, 2, None]
}

df = pd.DataFrame(data)
df.to_csv("sales.csv", index=False)
print("✅ Tạo file sales.csv thành công!")
print(df)
