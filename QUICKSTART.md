# 🚀 QUICKSTART GUIDE

## Quick Setup Instructions

-----

## 📋 Prerequisites

1.  **Node.js** (version 16+) - [https://nodejs.org/](https://nodejs.org/)
2.  **Python** (version 3.10+) - [https://www.python.org/](https://www.python.org/)
3.  **PostgreSQL** - [https://www.postgresql.org/](https://www.postgresql.org/)
4.  **Groq API Key** - [https://console.groq.com/](https://console.groq.com/)

-----

## ⚡ 5-Minute Setup

### Step 1: Create Database (2 minutes)

```bash
# Login to PostgreSQL
psql -U postgres

# Create Database
CREATE DATABASE crm_hcp_db;

# Exit
\q
```

### Step 2: Backend Setup (2 minutes)

```bash
# Navigate to Backend folder
cd backend

# Create Python virtual environment
python -m venv venv

# Activate Environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install Dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env file and add your details:
# DATABASE_URL=postgresql://postgres:password@localhost:5432/crm_hcp_db
# GROQ_API_KEY=your_api_key_here

# Create Database tables and insert sample data
python seed_db.py

# Start Server
python main.py
```

✅ Backend is running\! Check at: [http://localhost:8000](https://www.google.com/search?q=http://localhost:8000)

### Step 3: Frontend Setup (1 minute)

```bash
# Open a new terminal
# Navigate to Frontend folder
cd frontend

# Install Dependencies
npm install

# Start Development server
npm start
```

✅ Frontend is running\! Check at: [http://localhost:3000](https://www.google.com/search?q=http://localhost:3000)

-----

## 🎯 First Test

### Go to the Chat Interface and type:

```
"Log interaction with Dr. Rajesh Kumar about CardioMed, 
discussed efficacy, positive sentiment, shared brochure"
```

The AI Agent will automatically log your interaction\! ✨

-----

## 🎥 Video Recording Tips

### Task 1 Video (10-15 minutes):

**Part 1: Frontend Demo (5 min)**

1.  Show both interfaces (Form + Chat).
2.  Fill out the structured form.
3.  Log an interaction via the Chat interface.
4.  Retrieve an HCP profile.
5.  Perform sentiment analysis.

**Part 2: Tools Demo (5 min)**

  * Log Interaction
  * Edit Interaction
  * Get HCP Profile
  * Schedule Follow-up
  * Analyze Sentiment

**Part 3: Code Explanation (5 min)**

  * Show the LangGraph agent code.
  * Explain how the tools work.
  * Describe the Database flow.

### Task 2 Video (10-15 minutes):

**QMS Module Explanation:**

1.  Explain the flow of each module.
2.  Provide real-world examples (API/Raw Material).
3.  Use flowcharts to demonstrate processes.
4.  Explain from the perspective of a Quality Executive and a Production Manager.

-----

## 🐛 Common Problems & Solutions

### Problem 1: Backend is not running

**Solution:**

```bash
# Check database connection
# Is DATABASE_URL correct in the .env file?
# Is PostgreSQL running?
sudo service postgresql status
```

### Problem 2: Frontend cannot connect to backend

**Solution:**

```bash
# Is the backend running on port 8000?
# Check the Frontend .env file:
# REACT_APP_API_URL=http://localhost:8000/api
```

### Problem 3: Groq API error

**Solution:**

```bash
# Is the API key correct?
# Check your quota in the Groq dashboard.
# Is GROQ_API_KEY set correctly in the .env file?
```

-----

## 📂 Project Structure (For Reference)

```
ai-crm-hcp-module/
├── backend/                  # Python FastAPI
│   ├── main.py               # Main application
│   ├── agent.py              # LangGraph AI agent (5 tools)
│   ├── models.py             # Database models
│   └── seed_db.py            # Sample data
│
├── frontend/                 # React application
│   └── src/
│       ├── components/       # UI components
│       ├── redux/            # State management
│       └── App.js            # Main app
│
├── README.md                 # Detailed documentation
├── QUICKSTART.md             # This file
└── QMS_Module_Documentation.md # Task 2 guide
```

-----


