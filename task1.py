def profit(revenue:float, fixed_cost:float, tax_rate =18):

    if revenue < fixed_cost:
        return revenue - fixed_cost
    result = (revenue - fixed_cost) - ((revenue - fixed_cost) * tax_rate / 100)
    return result

data = [[15000,10000],[10000,7000],[30000,40000],[5000,7000]]

for month in data:
    print(profit(month[0], month[1]),profit(month[0], month[1], 20))