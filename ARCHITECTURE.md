# 🏗️ System Architecture

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                        │
│                      (React + Redux)                         │
│  ┌──────────────────────┐      ┌──────────────────────┐    │
│  │  Structured Form     │      │  Chat Interface      │    │
│  │  - Form validation   │      │  - Natural language  │    │
│  │  - Field inputs      │      │  - Conversation UI   │    │
│  └──────────────────────┘      └──────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                          │
                          │ HTTP/REST API
                          ↓
┌─────────────────────────────────────────────────────────────┐
│                    FASTAPI BACKEND                           │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              API Endpoints                            │  │
│  │  • /api/hcps          • /api/interactions            │  │
│  │  • /api/chat (AI Agent)                              │  │
│  └──────────────────────────────────────────────────────┘  │
│                          │                                   │
│                          ↓                                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              LANGGRAPH AI AGENT                       │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Tool 1: Log Interaction                       │  │  │
│  │  │  • LLM Summarization                           │  │  │
│  │  │  • Entity Extraction                           │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Tool 2: Edit Interaction                      │  │  │
│  │  │  • Field Updates                               │  │  │
│  │  │  • Validation                                  │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Tool 3: Get HCP Profile                       │  │  │
│  │  │  • History Retrieval                           │  │  │
│  │  │  • Profile Summary                             │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Tool 4: Schedule Follow-up                    │  │  │
│  │  │  • Action Planning                             │  │  │
│  │  │  • Reminder Creation                           │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  Tool 5: Analyze Sentiment Trends              │  │  │
│  │  │  • Trend Analysis                              │  │  │
│  │  │  • AI Recommendations                          │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
│                          │                                   │
│                          ↓                                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           GROQ LLM (gemma2-9b-it)                    │  │
│  │  • Natural Language Understanding                     │  │
│  │  • Response Generation                                │  │
│  │  • Context Processing                                 │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                          │
                          │ SQL Queries
                          ↓
┌─────────────────────────────────────────────────────────────┐
│                  DATABASE (PostgreSQL)                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │     HCPs     │  │ Interactions │  │   Products   │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│  ┌──────────────┐                                           │
│  │  Materials   │                                           │
│  └──────────────┘                                           │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

### Scenario 1: Structured Form Submission

```
User fills form
    ↓
Redux dispatches action
    ↓
Axios POST to /api/interactions
    ↓
FastAPI validates data
    ↓
SQLAlchemy creates record
    ↓
Database INSERT
    ↓
Return interaction object
    ↓
Redux updates state
    ↓
UI shows success message
```

### Scenario 2: Chat Interaction

```
User types message
    ↓
Redux dispatches chat action
    ↓
Axios POST to /api/chat
    ↓
FastAPI receives message
    ↓
LangGraph agent processes
    ↓
Agent analyzes intent
    ↓
Selects appropriate tool
    ↓
Tool executes (e.g., Log Interaction)
    ↓
LLM generates summary
    ↓
Database operation
    ↓
Agent returns response
    ↓
FastAPI sends response
    ↓
Redux updates chat
    ↓
UI displays AI message
```

## LangGraph Agent Flow

```
User Message
    ↓
┌─────────────────────┐
│   System Message    │
│ (Agent Instructions)│
└─────────────────────┘
    ↓
┌─────────────────────┐
│   Agent Node        │
│ • LLM processes     │
│ • Decides tool      │
└─────────────────────┘
    ↓
    ├─→ Need tool? ────→ ┌─────────────────────┐
    │                     │   Tool Node         │
    │                     │ • Execute tool      │
    │                     │ • Return result     │
    │                     └─────────────────────┘
    │                              │
    │                              ↓
    │                     Back to Agent Node
    │
    └─→ No tool needed ─→ ┌─────────────────────┐
                          │   END               │
                          │ • Final response    │
                          └─────────────────────┘
```

## Component Communication

### Frontend Components

```
App.js
  ├── LogInteractionForm
  │     ├── Uses: interactionSlice
  │     └── Uses: hcpSlice
  │
  └── ChatInterface
        ├── Uses: chatSlice
        └── Calls: /api/chat
```

### Backend Modules

```
main.py (FastAPI)
  ├── Endpoints
  │     ├── HCP routes
  │     ├── Interaction routes
  │     └── Chat route
  │
  ├── agent.py
  │     ├── LangGraph workflow
  │     ├── 5 Tools
  │     └── Groq LLM
  │
  ├── models.py
  │     ├── HCP model
  │     ├── Interaction model
  │     ├── Product model
  │     └── Material model
  │
  └── database.py
        └── SQLAlchemy setup
```

## Security Considerations

1. **API Keys**: Stored in .env, never committed to git
2. **CORS**: Configured in FastAPI for frontend access
3. **Input Validation**: Pydantic schemas validate all inputs
4. **SQL Injection**: SQLAlchemy ORM prevents injection
5. **Database Credentials**: Environment variables

## Scalability

### Current Setup (Development)
- Single server
- Local database
- Suitable for: Development, Testing, Small teams

### Production Considerations
- Load balancer for FastAPI
- Database connection pooling
- Redis for caching
- Celery for async tasks
- Docker containers
- Kubernetes orchestration

## Technology Choices

### Why React?
- Component-based architecture
- Large ecosystem
- Fast rendering with Virtual DOM

### Why Redux?
- Centralized state management
- Predictable state updates
- DevTools for debugging

### Why FastAPI?
- Fast performance
- Auto-generated API docs
- Type hints and validation
- Async support

### Why LangGraph?
- Purpose-built for AI agents
- State management for conversations
- Tool orchestration
- Easy to extend

### Why Groq?
- Fast inference
- Good model quality (gemma2-9b-it)
- Affordable pricing
- API compatibility

### Why PostgreSQL?
- ACID compliance
- Reliable
- Good for relational data
- Industry standard

## Deployment Architecture (Production)

```
                    ┌─────────────┐
                    │   Nginx     │
                    │ (Reverse    │
                    │  Proxy)     │
                    └─────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
┌───────▼──────┐  ┌───────▼──────┐  ┌──────▼───────┐
│   React      │  │   FastAPI    │  │   FastAPI    │
│   (Static)   │  │   Instance 1 │  │   Instance 2 │
│              │  │              │  │              │
└──────────────┘  └───────┬──────┘  └──────┬───────┘
                          │                 │
                          └────────┬────────┘
                                   │
                          ┌────────▼────────┐
                          │   PostgreSQL    │
                          │   (Primary)     │
                          └─────────────────┘
                                   │
                          ┌────────▼────────┐
                          │   PostgreSQL    │
                          │   (Replica)     │
                          └─────────────────┘
```

## Performance Metrics

### Expected Performance:
- API Response Time: < 200ms (without LLM)
- Chat Response Time: 2-5s (with LLM)
- Database Queries: < 50ms
- Frontend Load Time: < 2s

### Bottlenecks:
- LLM API calls (2-5s)
- Large dataset queries
- Complex sentiment analysis

### Optimizations:
- Database indexing
- Query optimization
- Caching frequent queries
- Async LLM calls
- Response streaming

---

**This architecture ensures:**
- ✅ Modularity
- ✅ Scalability
- ✅ Maintainability
- ✅ Clear separation of concerns
- ✅ Easy testing
