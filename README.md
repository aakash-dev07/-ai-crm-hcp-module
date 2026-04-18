# 🏥 AI-First CRM - HCP Module

An AI-powered Customer Relationship Management system for Healthcare Professionals (HCP) interactions in the Life Sciences industry.

## 📋 Project Overview

This project implements an AI-first CRM system specifically designed for field representatives in the pharmaceutical and life sciences industry. It features:

- **Dual Interface**: Structured form AND conversational chat interface for logging interactions
- **LangGraph AI Agent**: Powered by 5 specialized tools for HCP relationship management
- **LLM Integration**: Uses Groq's gemma2-9b-it model for intelligent data processing
- **Modern Tech Stack**: React + Redux frontend with Python FastAPI backend

---

## 🛠️ Tech Stack

### Frontend
- **React 18.2** - Modern UI framework
- **Redux Toolkit** - State management
- **Axios** - HTTP client
- **Google Inter Font** - Typography

### Backend
- **Python 3.10+** - Programming language
- **FastAPI** - Modern web framework
- **LangGraph** - AI agent orchestration framework
- **LangChain** - LLM integration
- **Groq** - LLM provider (gemma2-9b-it model)
- **SQLAlchemy** - ORM
- **PostgreSQL/MySQL** - Database

---

## 🤖 LangGraph AI Agent & Tools

The system includes a LangGraph-powered AI agent with 5 specialized tools:

### 1. **Log Interaction Tool** ⭐ (Required)
- Captures HCP interaction data
- Uses LLM for automatic summarization
- Extracts entities (products mentioned, concerns, action items)
- Generates professional interaction summaries

### 2. **Edit Interaction Tool** ⭐ (Required)
- Modifies existing interaction records
- Intelligent field mapping
- Maintains audit trail with timestamps

### 3. **Get HCP Profile Tool**
- Retrieves complete HCP profile
- Shows interaction history
- Displays recent engagements
- Provides quick insights

### 4. **Schedule Follow-up Tool**
- Schedules follow-up actions
- Links to original interactions
- Tracks action items
- Reminder management

### 5. **Analyze Sentiment Trends Tool**
- AI-powered sentiment analysis
- Identifies relationship health
- Provides actionable recommendations
- Trend visualization over time

---

## 🚀 Installation & Setup

### Prerequisites

- **Node.js** 16+ and npm
- **Python** 3.10+
- **PostgreSQL** or **MySQL**
- **Groq API Key** (Get from https://console.groq.com)

### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt --break-system-packages
```

4. **Create .env file**
```bash
cp .env.example .env
```

5. **Edit .env file with your credentials**
```env
DATABASE_URL=postgresql://user:password@localhost:5432/crm_hcp_db
GROQ_API_KEY=your_groq_api_key_here
```

6. **Initialize database and seed data**
```bash
python seed_db.py
```

7. **Run the backend server**
```bash
python main.py
```

Backend will run on: **http://localhost:8000**

API Documentation: **http://localhost:8000/docs**

---

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Start the development server**
```bash
npm start
```

Frontend will run on: **http://localhost:3000**

---

## 📊 Database Setup (PostgreSQL)

### Create Database

```bash
# Login to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE crm_hcp_db;

# Create user (optional)
CREATE USER crm_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE crm_hcp_db TO crm_user;
```

### Database Schema

The system includes the following tables:

- **hcps** - Healthcare Professional profiles
- **interactions** - HCP interaction records
- **products** - Product catalog
- **materials** - Marketing materials

---

## 🎯 Features

### Structured Form Interface
- ✅ Search and select HCP
- ✅ Multiple interaction types (Meeting, Call, Email, Conference, Sample Drop)
- ✅ Date and time picker
- ✅ Attendee management
- ✅ Topics discussion tracker
- ✅ Materials and samples distribution
- ✅ Sentiment tracking (Positive, Neutral, Negative)
- ✅ Outcomes and follow-up actions
- ✅ Voice note summarization support

### Conversational Chat Interface
- ✅ Natural language interaction logging
- ✅ AI-powered responses
- ✅ Tool invocation through chat
- ✅ Context-aware conversations
- ✅ Suggested prompts
- ✅ Real-time typing indicators

### AI Capabilities
- ✅ Automatic summarization
- ✅ Entity extraction
- ✅ Sentiment analysis
- ✅ Trend identification
- ✅ Actionable recommendations
- ✅ Follow-up scheduling

---

## 🎬 Usage Examples

### Using the Structured Form
1. Select HCP from dropdown
2. Choose interaction type
3. Fill in date, time, and details
4. Add topics discussed
5. Select sentiment
6. Add outcomes and follow-ups
7. Click "Log Interaction"

### Using the Chat Interface

**Example Prompts:**

```
"Log interaction with Dr. Rajesh Kumar about CardioMed, 
discussed efficacy, positive sentiment, shared brochure"

"Get profile of Dr. Priya Sharma"

"Analyze sentiment trends for Dr. Amit Singh"

"Edit interaction #5 to add new outcomes: 
Doctor agreed to prescribe to 10 patients"

"Schedule follow-up for interaction #3 on 2024-05-15 
to check patient feedback"
```

---

## 📁 Project Structure

```
ai-crm-hcp-module/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── agent.py                # LangGraph agent with 5 tools
│   ├── models.py               # SQLAlchemy models
│   ├── schemas.py              # Pydantic schemas
│   ├── database.py             # Database configuration
│   ├── seed_db.py              # Database seeding script
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example            # Environment variables template
│   └── .env                    # Your environment variables
│
├── frontend/
│   ├── public/
│   │   └── index.html          # HTML template
│   ├── src/
│   │   ├── components/
│   │   │   ├── LogInteractionForm.js
│   │   │   ├── LogInteractionForm.css
│   │   │   ├── ChatInterface.js
│   │   │   └── ChatInterface.css
│   │   ├── redux/
│   │   │   ├── store.js
│   │   │   ├── interactionSlice.js
│   │   │   ├── hcpSlice.js
│   │   │   └── chatSlice.js
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.js
│   │   ├── App.css
│   │   ├── index.js
│   │   └── index.css
│   ├── package.json
│   └── .env
│
└── README.md
```

---

## 🔧 API Endpoints

### HCP Endpoints
- `GET /api/hcps` - Get all HCPs
- `POST /api/hcps` - Create new HCP
- `GET /api/hcps/{id}` - Get specific HCP
- `GET /api/hcps/{id}/interactions` - Get HCP interactions

### Interaction Endpoints
- `GET /api/interactions` - Get all interactions
- `POST /api/interactions` - Create new interaction
- `GET /api/interactions/{id}` - Get specific interaction
- `PUT /api/interactions/{id}` - Update interaction
- `DELETE /api/interactions/{id}` - Delete interaction

### AI Agent Endpoint
- `POST /api/chat` - Chat with AI agent (LangGraph)

---

## 🧪 Testing the AI Tools

### Test Log Interaction Tool
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Log interaction with Dr. Kumar about CardioMed efficacy, positive sentiment, shared clinical trial brochure"}'
```

### Test Get HCP Profile Tool
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Get profile of Dr. Rajesh Kumar"}'
```

### Test Sentiment Analysis Tool
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Analyze sentiment trends for Dr. Priya Sharma"}'
```

---

## 🎥 Video Demonstration

The video demonstration should cover:

1. **Frontend Walkthrough** (5 minutes)
   - Show both structured form and chat interface
   - Demonstrate logging interactions
   - Show HCP selection and data entry

2. **LangGraph Tools Demo** (5 minutes)
   - Demonstrate all 5 tools working:
     - Log Interaction
     - Edit Interaction
     - Get HCP Profile
     - Schedule Follow-up
     - Analyze Sentiment Trends

3. **Code Architecture Explanation** (5 minutes)
   - Explain the flow from frontend to backend
   - Show how LangGraph agent orchestrates tools
   - Demonstrate LLM integration with Groq

---

## 🐛 Troubleshooting

### Database Connection Issues
```bash
# Check if PostgreSQL is running
sudo service postgresql status

# Restart PostgreSQL
sudo service postgresql restart
```

### Frontend Not Connecting to Backend
- Ensure backend is running on port 8000
- Check CORS settings in backend/main.py
- Verify .env file has correct API URL

### LangGraph Tool Errors
- Verify GROQ_API_KEY is set correctly
- Check Groq API quota/limits
- Ensure database session is properly initialized

---

## 📚 Additional Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React + Redux Tutorial](https://redux.js.org/tutorials/essentials/part-1-overview-concepts)
- [Groq API Documentation](https://console.groq.com/docs)

---

## 👨‍💻 Author

Created for Round 1 Assignment - AI-First CRM HCP Module

**Technologies Used:**
- Frontend: React, Redux Toolkit, Axios
- Backend: Python, FastAPI, LangGraph, LangChain
- LLM: Groq (gemma2-9b-it)
- Database: PostgreSQL
- Font: Google Inter

---

## 📝 License

This project is created for assignment purposes.

---

## 🙏 Acknowledgments

- LangChain and LangGraph teams for the amazing AI agent framework
- Groq for providing fast LLM inference
- FastAPI for the modern Python web framework
- React and Redux teams for the frontend framework

---

**Happy Coding! 🚀**
