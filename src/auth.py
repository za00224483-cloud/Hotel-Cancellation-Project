import bcrypt
from src.database import get_connection

def signup_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    
    # Check karein username pehle se hai ya nahi
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    if cursor.fetchone():
        conn.close()
        return False, "Username already exists"
    
    # Password ko hash karein
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    
    # Database mein save karein
    cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, hashed.decode()))
    conn.commit()
    conn.close()
    return True, "Signup successful"

def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    conn.close()
    
    if row is None:
        return False
        
    return bcrypt.checkpw(password.encode(), row[0].encode())