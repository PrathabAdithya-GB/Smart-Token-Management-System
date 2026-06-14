# Smart Token Management System

A modern web-based Token Queue Management System developed using Django that enables users to book service tokens online and monitor live queue status in real time.

The system reduces waiting time, eliminates physical queues, and improves customer experience through automated token generation and queue tracking.

---

# Project Overview

Smart Token Management System is designed to digitize queue management for organizations such as:

* Hospitals
* Banks
* Government Offices
* Utility Service Centers
* Customer Support Centers

Users can generate tokens online and track queue progress through a live dashboard.

Administrators can manage queues, call tokens, monitor statistics, and optimize service delivery.

---

# Key Features

## User Features

 User Registration & Login

 Book Service Tokens

 Select Service Categories

* General
* Medical
* Banking
* Government
* Bills
* Support

 Real-Time Queue Tracking

 View Current Serving Token

 Receive Queue Updates

 Token History

---

## Admin Features

 Admin Dashboard

 Manage Queue Status

 View Active Tokens

 Call Next Token

 Mark Tokens Completed

 Service-wise Statistics

 Daily Queue Analytics

 User Management

---

# Dashboard Features

The dashboard displays:

* Currently Serving Token
* Live Queue Status
* Waiting Count
* Completed Count
* Today's Total Tokens
* Queue Availability Status
* Real-Time Notifications

---

# Technology Stack

## Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap

## Backend

* Django 5.x
* Python 3.11+

## Database

* SQLite3

## Additional Features

* AJAX for Live Updates
* Real-Time Queue Monitoring
* Responsive UI Design

---

# Project Structure

```text
smart-token-system/
│
├── token_app/
├── templates/
├── static/
├── smart_token/
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

# Installation Guide

## Clone Repository

```bash
git clone https://github.com/your-username/smart-token-system.git
cd smart-token-system
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Apply Database Migrations

```bash
python manage.py migrate
```

## Create Superuser

```bash
python manage.py createsuperuser
```

## Run Development Server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000
```

---

# Supported Services

| Service    | Description                |
| ---------- | -------------------------- |
| General    | General Enquiries          |
| Medical    | Hospital & Clinic Services |
| Banking    | Banking Operations         |
| Government | Government Services        |
| Bills      | Utility Bill Payments      |
| Support    | Customer Support           |

---

# Future Enhancements

* QR Code Based Token Verification
* SMS Notifications
* Email Alerts
* AI-Based Queue Prediction
* Mobile Application
* Multi-Branch Support
* Voice Calling System
* Digital Display Integration
* Analytics Dashboard

---

# Project Objectives

* Eliminate Long Physical Queues
* Improve Customer Satisfaction
* Reduce Waiting Time
* Automate Queue Management
* Enable Real-Time Monitoring
* Improve Operational Efficiency

---

# Screenshots

## User Dashboard

Displays:

* Current Serving Token
* Live Queue
* Service Selection
* Token Booking Interface

## Admin Dashboard

Displays:

* Queue Statistics
* Active Tokens
* Completed Tokens
* Service Analytics

---

# Author

G.B. Prathab Adithya

Bachelor of Engineering (Computer Science and Engineering)

Email: [your-email@example.com](mailto:your-email@example.com)

LinkedIn: your-linkedin-profile

GitHub: your-github-profile

---

# License

This project is developed for educational, academic, and learning purposes.
