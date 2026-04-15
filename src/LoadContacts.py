import pandas as pd

def to_excel(data, path):
    df = pd.DataFrame(data)
    df["phone"] = df["phone"].apply(lambda x: ", ".join(x))
    df.to_excel(path, index=False)  