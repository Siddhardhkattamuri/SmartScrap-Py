# Smart E-Waste Management System

A professional-grade full-stack application for managing electronic waste disposal using React, Django REST Framework, and MySQL.

## Tech Stack

- **Frontend**: React.js (Vite) + Tailwind CSS + Axios + React Router
- **Backend**: Django + Django REST Framework
- **Database**: MySQL
- **Authentication**: JWT (JSON Web Tokens)
- **Storage**: Local filesystem for e-waste images

## Features

- User registration and authentication with JWT
- E-waste request submission with image upload
- Admin dashboard for managing requests
- Pickup scheduling with email notifications
- Status tracking (Pending, Scheduled, Completed, Cancelled)
- Role-based access control (Admin/User)

## Project Structure

```
smart_ewaste/
├── backend/                # Django Backend
│   ├── manage.py
│   ├── core/               # Django settings
│   ├── api/                # DRF app (models, views, serializers)
│   ├── media/              # Uploaded images (created at runtime)
│   └── requirements.txt
│
├── frontend/               # React Frontend
│   ├── src/
│   │   ├── api/            # Axios API calls
│   │   ├── components/     # React components
│   │   ├── context/        # Auth context
│   │   ├── pages/          # Page components
│   │   └── App.jsx
│   └── package.json
│
└── README.md
```

## Installation & Setup

### Prerequisites

- Python 3.8+
- Node.js 16+
- MySQL 8.0+
- pip (Python package manager)
- npm or yarn

### Step 1: Setup MySQL Database

```sql
CREATE DATABASE ewaste_db;
```

### Step 2: Setup Backend

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the backend directory (copy from `.env.example`):
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=ewaste_db
DB_USER=root
DB_PASSWORD=your-mysql-password
DB_HOST=localhost
DB_PORT=3306
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@ewaste.com
```

5. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Create a superuser (Admin account):
```bash
python manage.py createsuperuser
```

7. Run the development server:
```bash
python manage.py runserver
```

The backend will be available at `http://localhost:8000`

### Step 3: Setup Frontend

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/token/refresh/` - Refresh JWT token
- `GET /api/auth/profile/` - Get current user profile

### E-Waste Requests
- `GET /api/ewaste-requests/` - List all requests (filtered by user role)
- `POST /api/ewaste-requests/` - Create a new request
- `GET /api/ewaste-requests/{id}/` - Get request details
- `PATCH /api/ewaste-requests/{id}/` - Update request (Admin only for status)
- `DELETE /api/ewaste-requests/{id}/` - Delete request

### Admin
- `GET /api/admin/requests/?status=Pending` - Get requests by status

### Notifications
- `GET /api/notifications/` - Get user notifications
- `PATCH /api/notifications/{id}/read/` - Mark notification as read

## Usage

1. **Register/Login**: Create an account or login with existing credentials
2. **Submit Request**: Fill out the e-waste request form with device details and upload an image
3. **Admin Actions**: Admins can view all requests, schedule pickups, and update status
4. **Notifications**: Users receive notifications when their request status changes

## Database Models

### User
- Extends Django's AbstractUser
- Additional fields: role, phone, address

### EWasteRequest
- user (ForeignKey)
- device_type, brand, model
- condition (Working/Not Working/Damaged)
- quantity, image
- status (Pending/Scheduled/Completed/Cancelled)
- pickup_date, remarks

### Notification
- user (ForeignKey)
- message, is_read
- created_at

## Development Notes

- Media files are stored in `backend/media/ewaste_images/`
- JWT tokens are stored in localStorage
- CORS is configured for local development
- Email notifications are sent when pickup is scheduled (configure email settings in `.env`)

## Troubleshooting

### MySQL Connection Issues
- Ensure MySQL service is running
- Verify database credentials in `.env`
- Check if `mysqlclient` is properly installed

### Image Upload Issues
- Ensure `media` directory exists and has write permissions
- Check `MEDIA_ROOT` and `MEDIA_URL` in settings.py

### CORS Issues
- Verify `CORS_ALLOWED_ORIGINS` includes your frontend URL
- Check browser console for CORS errors

## License

This project is created for educational and demonstration purposes.



