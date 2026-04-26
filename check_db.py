import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

conn = pymysql.connect(
    host=os.getenv("MYSQL_HOST", "localhost"),
    user=os.getenv("MYSQL_USER", "root"),
    password=os.getenv("MYSQL_PASSWORD", ""),
    database=os.getenv("MYSQL_DATABASE", "task_manager")
)
cursor = conn.cursor()

print("=== MySQL Database: task_manager ===")
print()

# Show tables
cursor.execute("SHOW TABLES")
tables = [t[0] for t in cursor.fetchall()]
print("Tables:", tables)
print()

# Show table structure
cursor.execute("DESCRIBE tasks")
print("Table Structure (tasks):")
header = f"  {'Column':<15} {'Type':<20} {'Null':<6} {'Key':<5}"
print(header)
print("  " + "-" * 46)
for row in cursor.fetchall():
    print(f"  {row[0]:<15} {row[1]:<20} {row[2]:<6} {row[3]:<5}")
print()

# Show all data
cursor.execute("SELECT * FROM tasks")
print("Data in tasks table:")
print(f"  {'id':<5} {'description':<30} {'is_complete':<12}")
print("  " + "-" * 47)
for row in cursor.fetchall():
    complete = "True" if row[2] else "False"
    print(f"  {row[0]:<5} {row[1]:<30} {complete:<12}")

print()
print("Total rows:", cursor.rowcount)
conn.close()
