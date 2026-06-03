birth_year = int(input("Enter your birth year: "))

age_years = 2026 - birth_year
age_months = age_years * 12
age_days = age_years * 365
age_hours = age_days * 24
age_seconds = age_hours * 3600
age_microseconds = age_seconds * 1000000

print("Age in Years:", age_years)
print("Age in Months:", age_months)
print("Age in Days:", age_days)
print("Age in Hours:", age_hours)
print("Age in Seconds:", age_seconds)
print("Age in Microseconds:", age_microseconds)