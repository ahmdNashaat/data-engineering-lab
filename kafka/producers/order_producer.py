# kafka/producers/order_producer.py

"""
الوظيفة:
- توليد طلبات وهمية كل ثانية
- إرسالها لـ Kafka Topic
"""

from kafka import KafkaProducer
from faker import Faker
import json
import time
from datetime import datetime

fake = Faker(['ar_EG', 'en_US'])

producer = KafkaProducer(
    bootstrap_servers=['kafka:29092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

def generate_order():
    """توليد طلب واحد"""
    return {
        'order_id': f"ORD-{fake.uuid4()[:8]}",
        'customer': fake.name(),
        'email': fake.email(),
        'amount': round(fake.random_number(2) + fake.random.random(), 2),
        'status': fake.random_element(['pending', 'confirmed', 'delivered']),
        'timestamp': datetime.now().isoformat()
    }

# توليد مستمر
while True:
    order = generate_order()
    producer.send('orders', value=order)
    print(f"✅ أرسلت {order['order_id']}")
    time.sleep(1)