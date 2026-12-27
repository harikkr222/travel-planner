
CREATE TABLE cities (
    city_id SERIAL PRIMARY KEY,
    name    TEXT NOT NULL UNIQUE
);

CREATE TABLE trips (
    trip_id      SERIAL PRIMARY KEY,
    from_city_id INTEGER NOT NULL REFERENCES cities(city_id),
    to_city_id   INTEGER NOT NULL REFERENCES cities(city_id),
    mode         TEXT NOT NULL CHECK (mode IN ('train', 'bus')),
    departs      TIME NOT NULL,
    arrives      TIME NOT NULL,
    fare         INTEGER NOT NULL CHECK (fare > 0),
    seats        INTEGER NOT NULL CHECK (seats >= 0)
);
