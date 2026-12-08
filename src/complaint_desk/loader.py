import pandas as pd
from pydantic import ValidationError

from desk.models import complaint

def loaf_complanits(path):
    df=pd.read_csv(path, dtype=str).fillna("")
    good,refused=[],[]
    for row in df.to_dict(orient="records"):
        try:
            good.append(complaint(
                complaint_id=row["customer",],
                customer_id=row["cutomoerid"],
                channel=row{"channel"},
                text=row["complaint"],
                
            ))
        except validationerror as err:
            first=err.errors()[0]
            reason=f"{first['loc']}:{first['msg']}"
            refused.append({"row":row["complaintid"],"reason":reason})
            return good ,refused