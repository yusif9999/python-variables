# Python Variables Practice

Three small projects, ordered from easy to harder, that I wrote to practice the "Introduction to Variables" topic in Python.

## Projects

| # | Project | Level | File |
|---|---|---|---|
| 1 | Movie Card | Very Easy | [movie_card.py](movie_card.py) |
| 2 | Garden Cost Calculator | Easy | [garden_cost_calculator.py](garden_cost_calculator.py) |
| 3 | Bus Trip Tracker | Medium | [bus_trip_tracker.py](bus_trip_tracker.py) |

## Running the projects

You need Python 3 installed. No extra libraries are required.

Windows:

```powershell
py movie_card.py
py garden_cost_calculator.py
py bus_trip_tracker.py
```

macOS / Linux:

```bash
python3 movie_card.py
python3 garden_cost_calculator.py
python3 bus_trip_tracker.py
```

## 1. Movie Card

Stores a movie's title, director, year and duration in minutes in separate variables and prints them.

```
Interstellar
Christopher Nolan
2014
169
```

## 2. Garden Cost Calculator

Calculates the perimeter, area, wire cost, grass cost and total cost for a rectangular garden that is 8 meters wide and 12 meters long. Wire costs 50 TL per meter and grass costs 30 TL per square meter.

```
Perimeter: 40 m
Area: 96 m²
Wire cost: 2000 TL
Grass cost: 2880 TL
Total cost: 4880 TL
```

## 3. Bus Trip Tracker

Calculates the number of passengers and the money in the cash register, stop by stop, for a bus that departs empty. Every boarding passenger buys one ticket.

| Stop | Got off | Got on | Ticket price |
|---|---|---|---|
| 1 | 0 | 12 | 20 TL |
| 2 | 5 | 8 | 20 TL |
| 3 | 9 | 4 | 20 TL |
| 4 | 3 | 6 | 25 TL (5 TL increase) |

- **Passengers:** previous passengers - got off + got on
- **Cash:** previous cash + (got on × ticket price)

```
Stop 1 --> Passengers: 12 Cash: 240 TL
Stop 2 --> Passengers: 15 Cash: 400 TL
Stop 3 --> Passengers: 10 Cash: 480 TL
Stop 4 --> Passengers: 13 Cash: 630 TL
Total passengers boarded: 30
```

## Topics covered

- Creating variables
- Addition, subtraction and multiplication with variables
- Order of operations
- Printing output with `print()`
