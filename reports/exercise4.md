# Bug reports for exercise4.py

Line: 4
Problem: Hardcoded admin password in plaintext makes it easy for attackers to discover and exploit. This violates security best practices and exposes the system to unauthorized access.
Example: An attacker can simply inspect the source code and learn that the admin password is "admin123", allowing them to log in without authentication.
Fix: Replace the hardcoded password with a securely stored, randomly generated password using a secret management system or environment variables. Example: `ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "default_secure_password")`

Line: 7
Problem: The password comparison logic is flawed because it checks if ADMIN_PASSWORD is not empty before comparing, which allows bypassing authentication if the password is empty or missing.
Example: If an attacker passes an empty string as password, the function returns True because `ADMIN_PASSWORD != ""` is true, leading to unauthorized access.
Fix: Change the condition to directly compare the password with the admin password without checking for emptiness. Example: `return password == ADMIN_PASSWORD`

Line: 14
Problem: The function uses string concatenation to build SQL queries without escaping user input, making it vulnerable to SQL injection attacks.
Example: If an attacker passes username as "admin' OR '1'='1", the query becomes "SELECT * FROM users WHERE username = 'admin' OR '1'='1'", which returns all user rows and allows unauthorized access.
Fix: Use parameterized queries to safely handle user input. Example: `return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()`
