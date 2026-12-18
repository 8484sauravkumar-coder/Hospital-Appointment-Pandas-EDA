
import pandas as pd

# Load hospital appointment data
df = pd.read_csv("appointments.csv")

# Display all records
print("\n--- Hospital Appointment Data ---")
print(df)

# Total appointments
print("\nTotal Appointments:", len(df))

# Doctor-wise appointments
print("\n--- Doctor Wise Appointments ---")
print(df["Doctor"].value_counts())

# Department-wise appointments
print("\n--- Department Wise Appointments ---")
print(df["Department"].value_counts())

# Average patient age
print("\nAverage Patient Age:", df["Age"].mean())

# Data information
print("\n--- Dataset Information ---")
print(df.info())

# Statistical analysis
print("\n--- Statistical Summary ---")
print(df.describe())

# Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())
