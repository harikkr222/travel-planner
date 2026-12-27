# Travel Planner

A Python route finder that suggests other ways to reach a destination
when the direct train is full.

## Problem
When a direct train has no seats, travellers have to check other trains
and buses by hand and work out whether the timings connect. This project
does that search automatically.

## Features
- Reads trip data from a CSV file
- Skips trips with no available seats
- Finds direct routes and routes with one change
- Combines trains and buses in one journey
- Requires at least 30 minutes to change
- Shows the waiting time between trips
- Lists routes from cheapest to most expensive

## Project structure
| File | Purpose |
|---|---|
| `routes.py` | Loading, searching and printing routes |
| `trips.csv` | Sample trip data |

## Data format
| Column | Meaning | Example |
|---|---|---|
| from | Starting city | Thrissur |
| to | Arrival city | Coimbatore |
| mode | Train or bus | train |
| departs | Departure time (24-hour) | 08:00 |
| arrives | Arrival time (24-hour) | 11:00 |
| fare | Price in rupees | 150 |
| seats | Seats available | 20 |

## How it works
1. `load_trips` reads the CSV and keeps trips with seats.
2. `find_routes` checks for direct trips, then for pairs where the
   first trip ends where the second begins.
3. `wait_time` rejects pairs with less than 30 minutes between them.
4. `total_fare` adds up each route, which is used for sorting.
5. `print_route` displays the legs, waits and total.

## How to run
Requires Python 3. No extra packages are needed.

```
python routes.py
```

To search other cities, edit the `find_routes` call at the bottom of
`routes.py`.

## Sample output
```
Routes found: 2
Thrissur 08:00 -> Coimbatore 11:00 by train
   wait: 180 minutes
Coimbatore 14:00 -> Bengaluru 20:00 by train
Total fare: 400

Thrissur 08:00 -> Coimbatore 11:00 by train
   wait: 60 minutes
Coimbatore 12:00 -> Bengaluru 19:00 by bus
Total fare: 650
```

## Limitations
- The data is made up, not live
- Only one change is supported
- Overnight journeys and dates are not handled
- Routes are ranked by fare only, not total travel time

## Roadmap
- [ ] Store data in PostgreSQL
- [ ] Handle dates and overnight journeys
- [ ] Allow more than one change using a graph search
- [ ] Automate data collection with Airflow
- [ ] Add a Streamlit interface
- [ ] Add weather and places to stay and visit