import csv
import psycopg2

MIN_WAIT = 30

def load_trips():

        conn = psycopg2.connect(
            host="localhost", port=5434, dbname="travel",
            user="postgres", password="travel123"
        )
        cur = conn.cursor()
        cur.execute("""
            SELECT s.name, f.name, t.mode,
                   TO_CHAR(t.departs, 'HH24:MI'),
                   TO_CHAR(t.arrives, 'HH24:MI'),
                   t.fare, t.seats
            FROM trips t
            JOIN cities s ON t.from_city_id = s.city_id
            JOIN cities f ON t.to_city_id = f.city_id
            WHERE t.seats > 0;
        """)
        columns = ["from", "to", "mode", "departs", "arrives", "fare", "seats"]
        available = [dict(zip(columns, row)) for row in cur.fetchall()]
        conn.close()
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
def travel_time(route):
    start_time= to_minutes(route[0]["departs"])
    reach_time= to_minutes(route[-1]['arrives'])
    time_taken = reach_time - start_time
    return time_taken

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
    print('travel time:', travel_time(route),'minutes')
    print()

routes = find_routes("Thrissur", "Bengaluru")
print("Routes found:", len(routes))
choice=input('sort by affordable rate or travel time?')
if choice == "fast":
    routes.sort(key=travel_time)
else:
    routes.sort(key=total_fare)


for route in sorted(routes, key=total_fare):
    print_route(route)
