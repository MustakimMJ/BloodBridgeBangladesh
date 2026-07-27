-- BloodBridge Bangladesh Database Schema

CREATE DATABASE IF NOT EXISTS bloodbridge;
USE bloodbridge;

-- Users Table
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    password VARCHAR(255) NOT NULL,
    blood_group VARCHAR(5),
    gender VARCHAR(10),
    date_of_birth DATE,
    division VARCHAR(50),
    district VARCHAR(50),
    upazila VARCHAR(50),
    address TEXT,
    availability BOOLEAN DEFAULT 1,
    last_donation DATE,
    total_donations INT DEFAULT 0,
    lives_saved INT DEFAULT 0,
    profile_picture VARCHAR(255),
    user_type ENUM('donor', 'hospital', 'admin') DEFAULT 'donor',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_blood_group (blood_group),
    INDEX idx_district (district)
);

-- Emergency Requests Table
CREATE TABLE IF NOT EXISTS emergency_requests (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    patient_name VARCHAR(100),
    blood_group VARCHAR(5),
    hospital VARCHAR(100),
    division VARCHAR(50),
    district VARCHAR(50),
    upazila VARCHAR(50),
    required_date DATE,
    units_required INT,
    emergency_level ENUM('low', 'medium', 'high', 'critical'),
    phone VARCHAR(15),
    description TEXT,
    status ENUM('active', 'fulfilled', 'cancelled') DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_status (status),
    INDEX idx_blood_group (blood_group),
    INDEX idx_district (district)
);

-- Donation History Table
CREATE TABLE IF NOT EXISTS donations (
    id INT PRIMARY KEY AUTO_INCREMENT,
    donor_id INT NOT NULL,
    hospital_id INT,
    blood_group VARCHAR(5),
    units INT,
    donation_date DATE,
    status ENUM('completed', 'pending', 'rejected') DEFAULT 'completed',
    certificate_url VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (donor_id) REFERENCES users(id),
    INDEX idx_donor_id (donor_id),
    INDEX idx_date (donation_date)
);

-- Hospitals Table
CREATE TABLE IF NOT EXISTS hospitals (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    emergency_number VARCHAR(15),
    division VARCHAR(50),
    district VARCHAR(50),
    upazila VARCHAR(50),
    address TEXT,
    blood_bank_available BOOLEAN DEFAULT 1,
    user_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_district (district)
);

-- Blood Stock Table
CREATE TABLE IF NOT EXISTS blood_stock (
    id INT PRIMARY KEY AUTO_INCREMENT,
    hospital_id INT NOT NULL,
    blood_group VARCHAR(5),
    available_units INT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (hospital_id) REFERENCES hospitals(id),
    INDEX idx_hospital (hospital_id),
    INDEX idx_blood_group (blood_group)
);

-- Notifications Table
CREATE TABLE IF NOT EXISTS notifications (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    title VARCHAR(100),
    message TEXT,
    type ENUM('request', 'reminder', 'approval', 'emergency'),
    read_status BOOLEAN DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_user_id (user_id),
    INDEX idx_read (read_status)
);

-- Donation Camps Table
CREATE TABLE IF NOT EXISTS donation_camps (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    location VARCHAR(255),
    date DATE,
    time TIME,
    district VARCHAR(50),
    contact_person VARCHAR(100),
    contact_phone VARCHAR(15),
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Contact Messages Table
CREATE TABLE IF NOT EXISTS contact_messages (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100),
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample data (password for test users: password123)
-- Hashes are SHA256 of password123
INSERT INTO users (full_name, email, phone, password, blood_group, gender, date_of_birth, division, district, upazila, user_type) VALUES
('Admin User', 'admin@bloodbridge.com', '01700000000', 'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f', 'O+', 'Male', '1990-01-01', 'Dhaka', 'Dhaka', 'Mirpur', 'admin'),
('John Donor', 'john@example.com', '01701234567', 'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f', 'O+', 'Male', '1995-05-15', 'Dhaka', 'Dhaka', 'Mirpur', 'donor'),
('Sarah Ahmed', 'sarah@example.com', '01702345678', 'ef92b778bafe771e89245b89ecbc08a44a4e166c06659911881f383d4473e94f', 'A+', 'Female', '1998-03-20', 'Dhaka', 'Narayanganj', 'Savar', 'donor');

INSERT INTO hospitals (name, emergency_number, division, district, upazila, address, blood_bank_available) VALUES
('Dhaka Medical College Hospital', '9666701', 'Dhaka', 'Dhaka', 'Mirpur', '5 Secretariat Road, Dhaka', 1),
('Square Hospital', '8811111', 'Dhaka', 'Dhaka', 'Panthapath', '17 Bir Uttam A. K. Khandakar Road', 1),
('Bangladesh Medical College Hospital', '5510043', 'Dhaka', 'Dhaka', 'Dhanmondi', 'Unit Road, Dhanmondi', 1);

INSERT INTO blood_stock (hospital_id, blood_group, available_units) VALUES
(1, 'O+', 45),
(1, 'A+', 32),
(1, 'B+', 28),
(1, 'AB+', 15),
(2, 'O+', 38),
(2, 'A+', 25),
(2, 'B+', 20),
(2, 'AB+', 12),
(3, 'O+', 42),
(3, 'A+', 30),
(3, 'B+', 25),
(3, 'AB+', 18);
