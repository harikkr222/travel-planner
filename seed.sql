INSERT INTO cities (name) VALUES ('Thrissur'), ('Coimbatore'), ('Bengaluru');

INSERT INTO trips (from_city_id, to_city_id, mode, departs, arrives, fare, seats)
VALUES
  (1, 2, 'train', '08:00', '11:00', 150, 20),
  (2, 3, 'bus',   '12:00', '19:00', 500, 10)
  (2, 3, 'train', '14:00', '20:00', 250, 8);
