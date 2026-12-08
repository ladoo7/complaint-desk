from des. models import complaint

good = complaint(
    complaint_id="SB1001",channel="app",test="please block my card now"
    
)
bad=complaint(
    complaint_id="C1001",customer_id="1002",channel="fax",text="help"
    
)
print(bad)