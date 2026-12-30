import pandas as pd

invoices = pd.DataFrame(
    {
        "number": ["РН-000125", "ПН-77"],
        "total": [1000, 18540],
    }
)
invoices.loc[invoices["number"] == "РН-000125", "total"] = 1200

print("pandas", pd.__version__)
print("Разом до сплати:", invoices["total"].sum())
