import pandas as pd
import oracledb

# === CONFIG ===
EXCEL_PATH = r"<Path><name>.xlsx"
TABLE_NAME = "SCRIPT_EMBEDDINGS"

# === Oracle Client Init ===
oracledb.init_oracle_client(
    lib_dir=r"<>\Downloads\instantclient-basic-windows.x64-23.26.0.0.0\instantclient_23_0"
)

# === DB Connection ===
try:
    conn = oracledb.connect(
        user="<>",
        password="<>",
        dsn="<>"
    )
    print("✅ Connected to Oracle DB")
except Exception as e:
    print("❌ Connection failed:", e)
    exit(1)

cursor = conn.cursor()

# === Load Excel ===
df = pd.read_excel(EXCEL_PATH)

# Normalize column names to match
df.columns = [c.strip().upper().replace(" ", "_") for c in df.columns]

# Ensure the required columns exist in Excel
# Example
#if not {"SCRIPT_ID", "INPUT_PARAMETER", "ACTION"}.issubset(df.columns):
#    raise ValueError("Excel must have SCRIPT_ID, INPUT_PARAMETER, and ACTION columns.")

# === Update SQL ===
update_sql = f"""
UPDATE {TABLE_NAME}
SET INPUT_PARAMETER = :input_param,
    ACTION = :action
WHERE SCRIPT_ID = :script_id
"""

success_count = 0
no_match_count = 0

# === Perform updates ===
for _, row in df.iterrows():
    cursor.execute(update_sql, {
        "input_param": None if pd.isna(row["INPUT_PARAMETER"]) else str(row["INPUT_PARAMETER"]),
        "action": None if pd.isna(row["ACTION"]) else str(row["ACTION"]),
        "script_id": row["SCRIPT_ID"]
    })
    if cursor.rowcount > 0:
        success_count += 1
    else:
        no_match_count += 1

conn.commit()
cursor.close()
conn.close()

print(f"\n✅ Update complete. Success: {success_count}, No match found: {no_match_count}")
