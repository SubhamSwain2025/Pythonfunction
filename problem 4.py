# waf to conver usd to inr            inr = usd * conversion_rate
def conversion_rate(usd_value):
    inr_val = usd_value * 83
    print(usd_value,"usd",inr_val,"INR")
conversion_rate(100)
