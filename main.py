u = int(input("Units: "))

if u < 50:
    amt = u * 2.6 + 25
elif u <= 100:
    amt = 130 + (u-50)*3.25 + 35
elif u <= 200:
    amt = 292.5 + (u-100)*5.26 + 45
else:
    amt = 818.5 + (u-200)*8.45 + 75

print("Bill =", amt)    