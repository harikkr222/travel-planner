import csv

MIN_WAIT = 30

def load_trips():
    available = []
    with open("trips.csv", newline="") as file:
        for row in csv.DictReader(file):
            if int(row["seats"]) > 0:
                available.append(row)
    return available

def to_minutes(time):
    hours, minutes = time.split(":")
    return int(hours) * 60 + int(minutes)

def wait_time(first, second):
    return to_minutes(second["departs"]) - to_minutes(first["arrives"])

def find_routes(origin, destination):
    available = load_trips()
    routes = []
    for first in available:
        if first["from"] != origin:
            continue
        if first["to"] == destination:
            routes.append([first])
            continue
        for second in available:
            connects = second["from"] == first["to"] and second["to"] == destination
            if connects and wait_time(first, second) >= MIN_WAIT:
                routes.append([first, second])
    return routes

def total_fare(route):
    return sum(int(trip["fare"]) for trip in route)

def print_route(route):
    previous = None
    for trip in route:
        if previous:
            print("   wait:", wait_time(previous, trip), "minutes")
        print(trip["from"], trip["departs"], "->", trip["to"], trip["arrives"], "by", trip["mode"])
        previous = trip
    print("Total fare:", total_fare(route))
    print()

routes = find_routes("Thrissur", "Bengaluru")
print("Routes found:", len(routes))

for route in sorted(routes, key=total_fare):
    print_route(route)