CREATE TABLE IF NOT EXISTS dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date DATE NOT NULL,
    year INTEGER NOT NULL,
    quarter INTEGER NOT NULL,
    month INTEGER NOT NULL,
    month_name VARCHAR NOT NULL,
    day_of_week INTEGER NOT NULL,
    is_weekend BOOLEAN NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_person (
    person_key INTEGER PRIMARY KEY,
    person_id INTEGER NOT NULL,
    name VARCHAR NOT NULL,
    branch VARCHAR NOT NULL,
    plan VARCHAR NOT NULL,
    valid_from DATE NOT NULL,
    valid_to DATE NOT NULL,
    is_current BOOLEAN NOT NULL,
    CHECK (plan IN ('standart', 'premium')),
    CHECK (valid_from <= valid_to)
);

CREATE TABLE IF NOT EXISTS dim_item (
    item_key INTEGER PRIMARY KEY,
    item_id INTEGER NOT NULL UNIQUE,
    title VARCHAR NOT NULL,
    category VARCHAR NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    CHECK (price > 0)
);

CREATE TABLE IF NOT EXISTS dim_branch (
    branch_key INTEGER PRIMARY KEY,
    branch_name VARCHAR NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS fact_events (
    event_id INTEGER PRIMARY KEY,
    date_key INTEGER NOT NULL,
    person_key INTEGER NOT NULL,
    item_key INTEGER NOT NULL,
    branch_key INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    revenue DECIMAL(12,2) NOT NULL,

    FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
    FOREIGN KEY (person_key) REFERENCES dim_person(person_key),
    FOREIGN KEY (item_key) REFERENCES dim_item(item_key),
    FOREIGN KEY (branch_key) REFERENCES dim_branch(branch_key),

    CHECK (quantity > 0),
    CHECK (unit_price > 0),
    CHECK (revenue >= 0)
);