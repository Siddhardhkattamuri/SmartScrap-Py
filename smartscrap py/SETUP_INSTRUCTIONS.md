# Quick Setup Instructions

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.8+ installed
- ✅ Node.js 16+ installed
- ✅ MySQL 8.0+ installed and running
- ✅ pip and npm/yarn package managers

## Quick Start

### 1. Database Setup (MySQL)

```sql
CREATE DATABASE ewaste_db;
```

### 2. Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (copy from .env.example and update values)
# Important: Update DB_PASSWORD with your MySQL password

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run server
python manage.py runserver
```

Backend will run on: `http://localhost:8000`

### 3. Frontend Setup

```bash
# Navigate to frontend (in a new terminal)
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will run on: `http://localhost:5173`

## First Steps After Setup

1. Open `http://localhost:5173` in your browser
2. Register a new user account
3. Login with your credentials
4. Submit an e-waste request
5. Login as admin to manage requests

## Creating Admin Users

You have two options:

### Option 1: Django Admin Panel
1. Go to `http://localhost:8000/admin`
2. Login with superuser credentials
3. Navigate to Users section
4. Edit a user and set Role to "Admin"

### Option 2: Python Shell
```bash
python manage.py shell
```

```python
from api.models import User
user = User.objects.get(username='your_username')
user.role = 'Admin'
user.save()
```

## Common Issues

### MySQL Connection Error
- Verify MySQL is running: `mysql -u root -p`
- Check `.env` file has correct credentials
- Ensure database `ewaste_db` exists

### Port Already in Use
- Backend: Change port in `python manage.py runserver 8001`
- Frontend: Update `vite.config.js` port and proxy target

### CORS Errors
- Ensure backend CORS settings include your frontend URL
- Check `CORS_ALLOWED_ORIGINS` in `backend/core/settings.py`

### Image Upload Not Working
- Ensure `backend/media` directory exists
- Check file permissions on media directory
- Verify `MEDIA_ROOT` and `MEDIA_URL` in settings

## Testing the Application

1. **User Flow:**
   - Register → Login → Submit Request → View Requests

2. **Admin Flow:**
   - Login as Admin → View All Requests → Schedule Pickup → Update Status

3. **Email Notifications:**
   - Configure email settings in `.env`
   - When admin schedules pickup, user receives email

## Next Steps

- Customize the UI/UX to your preferences
- Add more features (notifications panel, search, filters)
- Deploy to production server
- Set up SSL/HTTPS
- Configure production database



