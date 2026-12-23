from src.mlproject.utils import read_sql_data

# Fetch latest data from MySQL
df = read_sql_data()

# Display updated data
print("\nLatest Updated Dataset:")

print(df.head(10).to_string(index=False))

# Display total records
print("\nTotal Records:", len(df))
