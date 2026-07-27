# BloodBridge Bangladesh 🩸

> A modern, premium-quality responsive web application for blood donation and emergency response across Bangladesh.

BloodBridge Bangladesh connects blood donors with patients instantly, saving lives one donation at a time. It features a fully-functional, production-ready platform built with HTML, CSS, JavaScript, Python, and MySQL.

## ✨ Features

- **User Authentication**: Secure login and registration system with SHA256 password hashing.
- **Donor Search**: Find blood donors easily by filtering through blood group, division, and district.
- **Emergency Requests**: Post urgent blood requests that reach hundreds of donors instantly with SMS/Email capability.
- **Hospital Directory**: Complete information about connected hospitals and blood banks.
- **Real-time Blood Stock**: Check blood availability at hospitals instantly.
- **Donor Dashboard**: Track your donations, view statistics, and get recognized for your contributions.
- **Leaderboard**: Recognition system for top donors with bronze, gold, and legend progression.
- **Responsive Design**: Mobile-first grid layouts working perfectly on desktop, tablet, and mobile.
- **Modern UI**: Beautiful design with smooth glassmorphism effects, shadows, and professional typography.

## 🛠 Tech Stack

- **Backend**: Python 3.8+ (Flask 2.3.3)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Database**: MySQL 5.7+
- **Authentication**: Session-based with SHA256 hashing

## 🚀 Quick Start (5 Minutes Setup)

Follow these steps to get your local environment running.

### 1. Install MySQL
Make sure MySQL is installed and running on your system.
```bash
# Ubuntu/Debian
sudo apt-get install mysql-server
# macOS
brew install mysql
```

### 2. Create Database
Navigate to the project directory and run the schema to create tables and insert dummy data:
```bash
mysql -u root -p < schema.sql
```
*(When prompted, enter your MySQL root password.)*

### 3. Install Python Dependencies
```bash
# It is recommended to use a virtual environment
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory:
```bash
cp .env.example .env
```
Edit `.env` with your MySQL credentials:
```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=bloodbridge
FLASK_ENV=development
```

### 5. Run the Application
```bash
python app.py
```
The application will start at: **http://localhost:5000**

**Test Credentials:**
- **Email:** john@example.com
- **Password:** password123

## 🗄️ Database Schema

The database is optimized for search queries with primary keys, foreign key constraints, and indexes on key columns.

1. `users` - Donor profiles, location, availability, and auth.
2. `emergency_requests` - Blood emergency requests & status tracking.
3. `donations` - Complete donation history and hospital records.
4. `hospitals` - Hospital information and emergency contacts.
5. `blood_stock` - Real-time blood availability.
6. `notifications` - User alerts system.
7. `donation_camps` - Upcoming donation events.
8. `contact_messages` - Contact form submissions.

## 📡 API Endpoints

### Authentication
- `POST /login` - User login
- `POST /register` - User registration
- `GET /logout` - User logout

### Users & Donors
- `GET /api/user` - Get current user info
- `GET /api/donors` - Search donors (filters: blood_group, division, district)
- `GET /api/leaderboard` - Get top 100 donors

### Emergencies & Hospitals
- `GET /api/emergency-requests` - Active requests (limit: 20)
- `POST /api/emergency-requests` - Create a new request
- `GET /api/hospitals` - Get hospital list (limit: 50)
- `GET /api/blood-stock` - Get blood availability

## 📁 Project Structure

```text
bloodbridge/
├── app.py                 # Main Flask application
├── schema.sql             # MySQL database schema
├── requirements.txt       # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css      # Main stylesheet (premium UI)
│   └── js/
│       └── utils.js       # Utility functions
└── templates/             # 12 HTML templates
    ├── index.html         # Landing page
    ├── dashboard.html     # User dashboard
    ├── search-donor.html  # Search donors
    └── ...
```

## ❓ Troubleshooting

- **MySQL Connection Error (111):** Ensure the MySQL service is running (`sudo systemctl start mysql` or `net start MySQL80`).
- **Database Not Found (1049):** Make sure you ran `mysql -u root -p < schema.sql` successfully.
- **Port Already in Use:** Change the port in `app.py` on the last line `app.run(debug=True, port=5001)`.

## 🎯 Future Enhancements

- [ ] Real-time Email & SMS notifications for emergencies
- [ ] Admin analytics dashboard
- [ ] Blood donation certificates (PDF generation)
- [ ] AI-powered donor matching
- [ ] Native iOS/Android apps

## 📄 License

This project is provided for educational and non-profit use. 

---
**BloodBridge Bangladesh** - Connecting blood donors with patients across Bangladesh instantly. Saving lives, one donation at a time. 🩸
