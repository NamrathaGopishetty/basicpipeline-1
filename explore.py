import pandas as pd
import psycopg2

df = pd.read_csv(r"C:\Users\Sneha Gopishetty\Downloads\BasicPipeline-main\data\telehealth_appointments.csv")
# print("prints first % rows of the table")
# print(df.head())
# print("printing the information of the table")
# print(df.info())
# print("it gives the statstics of the data ")
# print(df.describe())
# print(df.isnull().sum()) #Missing values in each column
# df = df.dropna() #removes rows which have null values fefault is rows df.dropna(axis=1) gives colums.

# df.to_csv("prepared_file.csv", index=False)# here the data is copied into csv if index!=false the extra index colum will be added to copied file.

# print("Prepared dataset saved as prepared_file.csv")
# print(df.head())

conn = psycopg2.connect(
    host="localhost",
    database="test_db",
    user="postgres",
    password="Nammu@0408",
    port="5432"
)

cursor = conn.cursor()
print("Connected to PostgreSQL successfully")
print(df.columns)


cursor.execute("""
CREATE TABLE IF NOT EXISTS test (
appointment_id TEXT,
scheduled_at TEXT,
specialty TEXT,
insurance_type TEXT,
device TEXT,
language TEXT,
patient_age INT,
doctor_experience INT,
is_weekend INT,
previous_visits INT,
chronic_condition INT,
consultation_fee FLOAT,
waiting_time INT,
follow_up INT,
satisfaction_score FLOAT,
no_show INT
)
""")

conn.commit()
print("Table craeted")

with open("prepared_file.csv", "r") as f:
    next(f)  # skip header row
    cursor.copy_from(f, "test", sep=",")

conn.commit()

print("CSV data inserted successfully")

cursor.execute("select * from test LIMIT 5")
rows=cursor.fetchall()
for i in rows:
    print(i)
