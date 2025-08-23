from flask import Flask
import mysql.connector

app = Flask(__name__)

# Replace with your RDS details
db_config = {
    'host': '<RDS-ENDPOINT>',
    'user': 'admin',
    'password': 'Password123',
    'database': 'geca-db'   
}

@app.route('/')
def index():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        # Create table 
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            department VARCHAR(50),
            year INT,
            email VARCHAR(100)
        )
        """)

        # Insert sample records 
        cursor.execute("SELECT COUNT(*) FROM students")
        count = cursor.fetchone()[0]
        if count == 0:
            cursor.execute("INSERT INTO students (name, department, year, email) VALUES ('Alice Johnson', 'Computer Science', 2, 'alice@example.com')")
            cursor.execute("INSERT INTO students (name, department, year, email) VALUES ('Bob Smith', 'Electronics', 3, 'bob@example.com')")
            cursor.execute("INSERT INTO students (name, department, year, email) VALUES ('Charlie Brown', 'Mechanical', 1, 'charlie@example.com')")
            cursor.execute("INSERT INTO students (name, department, year, email) VALUES ('Diana Prince', 'Electrical', 4, 'diana@example.com')")
            conn.commit()

        # Fetch all students
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()

        # Build HTML output as a table
        html = "<h1>Student Records (AWS Flask 2-Tier App)</h1>"
        html += "<table border='1' cellpadding='8'><tr><th>ID</th><th>Name</th><th>Department</th><th>Year</th><th>Email</th></tr>"
        for row in rows:
            html += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td><td>{row[4]}</td></tr>"
        html += "</table>"

        cursor.close()
        conn.close()

        return html

    except Exception as e:
        return f"<h1>Database connection failed:</h1><p>{str(e)}</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)  
