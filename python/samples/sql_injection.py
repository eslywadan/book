import sqlite3

# Setup (Create database and table)
conn = sqlite3.connect(':memory:')  # In-memory DB for quick test
cursor = conn.cursor()
cursor.execute('CREATE TABLE users (username TEXT, password TEXT)')
cursor.execute('INSERT INTO users VALUES ("alice", "wonderland")')
cursor.execute('INSERT INTO users VALUES ("bob", "builder")')
conn.commit()

# --- Vulnerable login function ---
def login(username, password):
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    print("[DEBUG] SQL Query:", query)
    cursor.execute(query)
    return cursor.fetchone()

# Normal usage
user = login('alice', 'wonderland')
print("Login OK:", user)

# ⚡ HACKING ATTACK
hacked_user = login("' OR '1'='1' --", "anything")
print("Hacked Login:", hacked_user)