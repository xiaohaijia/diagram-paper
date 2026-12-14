-- 每一行预订独立编号。房间和预订人均可尚无预订。
PRAGMA foreign_keys = ON;

CREATE TABLE guest (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE room (
    id INTEGER PRIMARY KEY,
    number TEXT NOT NULL UNIQUE
);

CREATE TABLE booking (
    id INTEGER PRIMARY KEY,
    guest_id INTEGER NOT NULL REFERENCES guest(id),
    room_id INTEGER NOT NULL REFERENCES room(id)
);
