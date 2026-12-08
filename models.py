from typing import Literal
from pydantic import BaseModel, field_serializer

class complaint(BaseModel):
     complaint_id:str =Field(pattern="r^C\d{3}$")
     customer_id: str =Field(pattern="r^SB{4}$")
     channel: Literal["app","branch","email","phonr"]
     text: str =Field(min_length=10)
     
     
     class triage(basemodel):
         category:Literal["card","loan","accoount","digital]
         urgency:Literal["low","medium","high"]
          reason:str = field(min_length=3,max_length=200  )