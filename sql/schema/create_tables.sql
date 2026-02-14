-- sql/schema/create_tables.sql

-- جدول الطلبات الخام
CREATE TABLE orders (
    order_id VARCHAR(50) PRIMARY KEY,
    customer VARCHAR(100),
    email VARCHAR(100),
    amount DECIMAL(10,2),
    status VARCHAR(20),
    timestamp TIMESTAMP
);

-- جدول الإحصائيات اليومية
CREATE TABLE daily_stats (
    date DATE PRIMARY KEY,
    total_orders INT,
    revenue DECIMAL(12,2),
    avg_order DECIMAL(10,2)
);

-- Indexes للسرعة
CREATE INDEX idx_orders_timestamp ON orders(timestamp);
CREATE INDEX idx_orders_status ON orders(status);