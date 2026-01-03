hairstyles = ["bouffant", "pixie", "dreadlocks", "crew", "bowl", "bob", "mohawk", "flattop"]

prices = [30, 25, 40, 20, 20, 35, 50, 35]

last_week = [2, 3, 5, 8, 4, 4, 6, 2]
total_price = 0
for price in prices:
   total_price+=price
# print(total_price)

average_price = total_price / len(prices)
print("Averge Haircut Price: " + str(average_price
))
new_prices=[]
for price in prices:
     new_prices.append(price - 5)

print("New Haircut Price after $5 discount: " + str(new_prices))

total_revenue = 0
for i in range(len(hairstyles)):
  total_revenue += prices[i] * last_week[i]
print("Total Revenue:" + str(total_revenue))

average_daily_revenue = total_revenue / 7
print("Daily Average Sale:" + str(average_daily_revenue))

cuts_under_30 = []
for i in range(len(new_prices)):
      if new_prices[i] < 30:
           cuts_under_30.append(new_prices[i])

print("Haircut are under 30 dollars:" +  str(cuts_under_30))