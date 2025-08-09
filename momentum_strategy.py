# Python Mini Project 2 :
# Scenario: Simulated Stock Trading Bot

'''Objective: Create a Python script that simulates trading over a dataset 
   containing historical stock prices. The bot will decide whether to buy,
   hold, or sell based on the momentum calculated as the difference between
   the current price and the average price of the last few days.'''

historical_prices = [3200,3201,3203,3198,3205,3207,3204,3202,3201] # dataset
n = 3  # calculate the average of last three days to find out momentum or trend
average = sum(historical_prices[-n:]) / 3
active_price = float(input("Enter Today's Price"))
if(active_price > average):
    print("Sucessfully Placed a Sell Trade")
elif(active_price < average):
    print("Sucessfully Placed a Buy Trade")
else:
    print("No Trade")
