# kafka/consumers/order_consumer.py

"""
الوظيفة:
- استقبال الطلبات من Kafka
- حفظها في PostgreSQL
"""

from kafka import KafkaConsumer
import psycopg2
import json

consumer = KafkaConsumer(
    'orders',
    bootstrap_servers=['kafka:29092'],
    value_deserializer=lambda m: json.loads(m.decode('utf-8')),
    group_id='order-processors'
)

# الاتصال بقاعدة البيانات
conn = psycopg2.connect(
    host='postgres',
    database='ecommerce',
    user='admin',
    password='admin123'
)

for message in consumer:
    order = message.value
    
    # حفظ في قاعدة البيانات
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO orders (order_id, customer, email, amount, status, timestamp)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (order_id) DO NOTHING
    """, (
        order['order_id'],
        order['customer'],
        order['email'],
        order['amount'],
        order['status'],
        order['timestamp']
    ))
    conn.commit()
    
    print(f"💾 حفظت {order['order_id']}")