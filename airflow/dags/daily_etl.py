# airflow/dags/daily_etl.py

"""
الوظيفة:
- كل يوم الساعة 2 صباحاً
- يجمع بيانات الأمس
- يحسب الإحصائيات
- يحفظها في جدول تحليلات
"""

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

def daily_summary(**context):
    """حساب ملخص يومي"""
    import psycopg2
    
    conn = psycopg2.connect(...)
    cursor = conn.cursor()
    
    # حساب الإحصائيات
    cursor.execute("""
        INSERT INTO daily_stats (date, total_orders, revenue)
        SELECT 
            DATE(timestamp) as date,
            COUNT(*) as total_orders,
            SUM(amount) as revenue
        FROM orders
        WHERE DATE(timestamp) = CURRENT_DATE - INTERVAL '1 day'
        GROUP BY date
    """)
    conn.commit()

dag = DAG(
    'daily_etl',
    start_date=datetime(2024, 1, 1),
    schedule_interval='0 2 * * *',  # كل يوم 2 صباحاً
    catchup=False
)

task = PythonOperator(
    task_id='calculate_daily_summary',
    python_callable=daily_summary,
    dag=dag
)