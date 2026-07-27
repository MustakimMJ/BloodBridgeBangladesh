# BloodBridge Bangladesh - Setup Guide

## Quick Start

### Step 1: Install MySQL
Make sure MySQL is installed and running on your system.

```bash
# Ubuntu/Debian
sudo apt-get install mysql-server

# macOS
brew install mysql

# Windows
# Download from https://dev.mysql.com/downloads/mysql/
```

### Step 2: Create Database
Navigate to the project directory and run:

```bash
mysql -u root -p < schema.sql
```

When prompted, enter your MySQL root password.

### Step 3: Install Python Dependencies

```bash
# Make sure you have Python 3.8+ installed
python --version

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Configure Environment

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` with your database credentials:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=bloodbridge
FLASK_ENV=development
```

### Step 5: Run the Application

```bash
python app.py
```

The application will start at: **http://localhost:5000**

## Access the Application

### Landing Page
Visit **http://localhost:5000** to see the landing page

### Login
Go to **http://localhost:5000/login**

Use these test credentials:
```
Email: john@example.com
Password: password123
```

Or create a new account at **http://localhost:5000/register**

## Database Tables

The database includes the following tables:

1. **users** - Donor and user profiles
2. **emergency_requests** - Blood emergency requests
3. **donations** - Donation history
4. **hospitals** - Hospital information
5. **blood_stock** - Real-time blood availability
6. **notifications** - User notifications
7. **donation_camps** - Upcoming camps
8. **contact_messages** - Contact form submissions

## Troubleshooting

### MySQL Connection Error
```
ERROR 2003: Can't connect to MySQL server on 'localhost' (111)
```

**Solution**: Make sure MySQL is running:
```bash
# Ubuntu/Debian
sudo systemctl start mysql

# macOS
mysql.server start

# Windows
net start MySQL80
```

### Database Not Found
```
ERROR 1049: Unknown database 'bloodbridge'
```

**Solution**: Run the schema file again:
```bash
mysql -u root -p bloodbridge < schema.sql
```

### Python Module Not Found
```
ModuleNotFoundError: No module named 'flask'
```

**Solution**: Reinstall dependencies:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Port Already in Use
```
OSError: [Errno 98] Address already in use
```

**Solution**: Change the port in `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Change to different port
```

## Project Structure

```
bloodbridge/
├── app.py                 # Main Flask application (330 lines)
├── schema.sql            # MySQL database schema (162 lines)
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
├── README.md            # Full documentation
├── SETUP.md            # This file
│
├── static/
│   ├── css/
│   │   └── style.css   # Main stylesheet (843 lines)
│   └── js/
│       └── utils.js    # Utility functions (340 lines)
│
└── templates/           # HTML templates (11 files, 118 KB)
    ├── index.html           # Landing page
    ├── login.html           # Login page
    ├── register.html        # Registration
    ├── dashboard.html       # User dashboard
    ├── profile.html         # User profile
    ├── search-donor.html    # Search donors
    ├── emergency-request.html
    ├── hospitals.html
    ├── blood-banks.html
    ├── donation-history.html
    ├── notifications.html
    └── leaderboard.html
```

## Features Overview

### Public Pages
- **Home** - Landing page with statistics and features
- **Search Donor** - Find donors by blood group and location
- **Emergency Request** - Post urgent blood requests
- **Hospitals** - Browse connected hospitals
- **Blood Banks** - Check real-time blood stock
- **Leaderboard** - Top donors recognition

### User Dashboard (Login Required)
- **Dashboard** - Statistics and recent activity
- **Profile** - Personal information and stats
- **Donation History** - Track all donations
- **Notifications** - User alerts and updates

## Technology Stack

- **Backend**: Python 3.8+
- **Framework**: Flask 2.3.3
- **Database**: MySQL 5.7+
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Authentication**: Session-based with SHA256 hashing

## Color Scheme

The application uses a professional color palette:

- **Primary Red**: #E63946 (Main brand color)
- **Secondary Blue**: #457B9D (Accent)
- **Light Background**: #F8FAFC
- **Dark Text**: #1F2937
- **Success Green**: #22C55E
- **Warning Orange**: #F59E0B

## Performance

- **CSS**: 15 KB (843 lines) - Single stylesheet
- **JavaScript**: 8.4 KB (340 lines) - Utility functions
- **HTML Templates**: 11 templates totaling 118 KB
- **Database**: Optimized with indexes on frequently queried columns

## Security Features

- Password hashing using SHA256
- SQL injection prevention with parameterized queries
- CORS enabled for API endpoints
- Session-based authentication
- Input validation on all forms

## Next Steps

1. Customize the hospital and blood bank data in the database
2. Add real hospital information
3. Set up email notifications
4. Implement SMS alerts for emergencies
5. Add admin dashboard for management
6. Deploy to production server

## Support

For issues or questions:
1. Check the README.md for detailed documentation
2. Review the Flask logs for errors
3. Verify database connection settings
4. Ensure MySQL is running and accessible

## License

This project is provided for educational and non-profit use.

---

**Enjoy using BloodBridge Bangladesh!** 🩸
