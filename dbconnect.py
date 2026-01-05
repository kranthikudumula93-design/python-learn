import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port="5432",
    database="postgres",
    user="app_user",
    password="app123"
)

cur = conn.cursor()

cur.execute("SELECT * FROM rakesh;")
rows = cur.fetchall()

for row in rows:
    print(row)

cur.close()
conn.close()