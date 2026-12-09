import pandas as pd
from pydantic import ValidationError

from  complaint_desk.models import Complaint

def loaf_complanits (path) :
    df=pd.read_csv(path, dtype=str).fillna("")
    good,refused=[],[]
    for row in df.to_dict(orient="records"):
        try:
            good.append(Complaint(
                customer_id=row["customerid"],
                complaint_id=row["complaintid"],
                channel=row["channel"],
                text=row["complaint"],
            )
            )
        except ValidationError as err:
            first=err.errors()[0]
            reason=f"{first['loc']}:{first['msg']}"
            refused.append({"row":row["complaintid"],"reason":reason})
            return good ,refused