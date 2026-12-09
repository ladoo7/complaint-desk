import json
import os

from  dotenv import load_dotenv
from openai import asyncOpenai
from pydantic import ValidationError

from desk.models import  Triage

# E C I M A .....5 layer of AI
system=(
    "you triage customer complaintfrom setu bank.\n"
    "reply with json only,with exactly these keys:\n"
    '"category":one of "card","loan","account","digital"\n'
    '"urgency":one of "low',"medium","high"\n'
    '"reason":one short sentence explaining your choice\n'
    "card:debit or credit cards,atm,pins,card transaction.\n"
    "accunt:savings,current,salary or deposit accounts,balance,charges,kyc.\n"
    "digital: the mobile app ,net banking,upi,otps,the website.\n"
    "high:money lost or at risk ,fraud,or the customer access issues.\n"
    "medium:something is wrong but nothing is at imediate risk.\n"
    "low: aquestion or request for infromation"

def make_client():
load_dotenv(override=true)
client=asyncopenai
base_url-os.getenv("base_url"),api_key=os.getenv("api_key"),max_ties=5
returnclient,os.getenv("model")
async def classify(client,model,text):
messages=[{"role":"system","context":system},{"role":"user","content":test}
rep]ly=await client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=0,
    response_format={"type":"json_obeject"},
    
)
usage={
    "prompt_tokens": reply.usage.prompt_tokens,
    "completion_tokens":reply.usage.co,pletion_tokens,
    
}

raw=reply.cjoices[0].message.Content
    try:
    return  Triage(**json.load(raw)),usage
    except (json.JSONDecodeerror,  ValidationError,Typerror):
    return None,usage
)