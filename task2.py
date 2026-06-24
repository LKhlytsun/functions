def convert(amount:float, rate:float, fee_percentage:float = 0):
    return amount*rate*(1- fee_percentage/100)

def convert2(amount:float, rate:float, fee_percentage:float = 0):
    return amount/rate*(1-fee_percentage/100)

print(convert2(1000, 42))
print(convert(50, 44.5, 10))
