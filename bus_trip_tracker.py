# Medium Level Project --> Bus Trip Tracker

# To do : The bus departs empty with no money in the cash register. A ticket costs 20 TL and every boarding passenger buys one ticket. Print the status after each stop

ticketPrice = 20 # TL

firstStop = 12 # Number of passengers boarding at the stop

firstStopCash = firstStop * ticketPrice

print("Stop 1 --> Passengers:",firstStop,"Cash:",firstStopCash,"TL")

secondStopPassengersOff = 5

secondStopPassengersOn = 8

secondStop = firstStop - secondStopPassengersOff + secondStopPassengersOn # 5 people got off, 8 people got on

secondStopCash = secondStopPassengersOn * ticketPrice + firstStopCash # I left out the parentheses on purpose, because multiplication and division are done first.

print("Stop 2 --> Passengers:",secondStop,"Cash:",secondStopCash,"TL")

thirdStopPassengersOff = 9

thirdStopPassengersOn = 4

thirdStop = secondStop - thirdStopPassengersOff + thirdStopPassengersOn # 9 people got off, 4 people got on

thirdStopCash = thirdStopPassengersOn * ticketPrice + secondStopCash

print("Stop 3 --> Passengers:",thirdStop,"Cash:",thirdStopCash,"TL")

priceIncrease = 5 # The ticket price went up by 5 TL

newTicketPrice = ticketPrice + priceIncrease # Price increase of 5 TL

fourthStopPassengersOff = 3

fourthStopPassengersOn = 6

fourthStop = thirdStop - fourthStopPassengersOff + fourthStopPassengersOn # 3 people got off, 6 people got on

fourthStopCash = fourthStopPassengersOn * newTicketPrice + thirdStopCash

totalBoarded = firstStop + secondStopPassengersOn + thirdStopPassengersOn + fourthStopPassengersOn

print("Stop 4 --> Passengers:",fourthStop,"Cash:",fourthStopCash,"TL")

print("Total passengers boarded:",totalBoarded)