import psycopg2

conn = psycopg2.connect(
    host="ballast.proxy.rlwy.net",
    port=10954,
    user="postgres",
    password="FAhGUQyTBoNhghRfNxaVjrqxIDZiFWcG",
    database="railway"
)

if conn:
    print("connection successful!")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS MIST (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    age INT
)
""")

conn.commit()

# cursor.execute("INSERT INTO MIST(id,name,rool_no) VALUES(1,'navya',545),(2,'sukku',505)")
# conn.commit()

cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
print(rows)
cursor.execute("UPDATE students SET age=21 WHERE id=1")
conn.commit()
print("RECORD updated successfully!")
cursor.execute("DELETE FROM students age=21 WHWRE id=1")
conn.commit()
print("RECORD deleted successfully!")
