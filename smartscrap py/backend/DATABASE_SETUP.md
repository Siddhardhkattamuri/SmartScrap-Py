# Database Setup Guide

## MySQL Database Configuration

### Step 1: Create the Database

Connect to your MySQL server and run:

```sql
CREATE DATABASE ewaste_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### Step 2: Update .env File

In the `backend/.env` file, set your MySQL credentials:

```env
DB_NAME=ewaste_db
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```

### Step 3: Install MySQL Client

Make sure you have the MySQL client library installed:

```bash
# On Ubuntu/Debian
sudo apt-get install python3-dev default-libmysqlclient-dev build-essential

# On macOS
brew install mysql-client

# On Windows
# Install MySQL Connector/C from MySQL website
```

### Step 4: Run Migrations

After setting up your database connection, run:

```bash
cd backend
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Admin User

```bash
python manage.py createsuperuser
```

This will create an admin account that you can use to login to both the Django admin panel and the application.

## Database Schema

The following tables will be created automatically:

1. **api_user** - Custom user table with role, phone, and address fields
2. **api_ewasterequest** - E-waste pickup requests
3. **api_notification** - User notifications

## Troubleshooting

### mysqlclient Installation Issues

If you encounter errors installing `mysqlclient`, try:

```bash
pip install mysqlclient --no-cache-dir
```

Or use `pymysql` as an alternative:

1. Install pymysql: `pip install pymysql`
2. Add to `backend/core/__init__.py`:

```python
import pymysql
pymysql.install_as_MySQLdb()
```

### Connection Refused Error

- Ensure MySQL service is running
- Verify MySQL credentials
- Check if MySQL is listening on the correct port (default: 3306)



