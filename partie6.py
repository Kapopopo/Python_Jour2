import pandas as pd

def native_csv_read(file):
    df = pd.read_csv(file)
    for _, row in df.iterrows():
        print(f"'{row[0]}', '{row[1]}', '{row[2]}'", end='  ')

native_csv_read("orders.csv")
