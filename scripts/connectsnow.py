import snowflake.connector

# Connect to Snowflake
conn = snowflake.connector.connect(
    user='USER',
    password='sn0wf@ll',
    account='SFSEHOL-CITI_WEALTH_HACKATHON_2025_ACTJPK',  # e.g., xy12345.east-us-2.azure
    warehouse='GUARDIANS_WH2',
    database='GUARDIANS_DB',
    schema='GUARDIANS_DB_DEV',
    role='ATTENDEE_ROLE'
)

# Execute a query
cursor = conn.cursor()
cursor.execute("SELECT CURRENT_USER(), CURRENT_REGION(), CURRENT_ACCOUNT()")
print(cursor.fetchone())

# Close connection
cursor.close()
conn.close()