-- SQLite-compatible schema. Import data/retail_orders.csv into this table.
CREATE TABLE retail_orders (
    order_id TEXT PRIMARY KEY,
    order_date DATE NOT NULL,
    customer_id TEXT,
    brand TEXT,
    category TEXT,
    city TEXT,
    payment_mode TEXT,
    quantity INTEGER,
    unit_price REAL,
    is_returned INTEGER CHECK (is_returned IN (0,1)),
    return_reason TEXT,
    delivery_days INTEGER,
    satisfaction_score INTEGER,
    revenue REAL
);
