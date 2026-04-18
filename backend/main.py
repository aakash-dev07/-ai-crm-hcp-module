from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import uvicorn

from database import init_db, get_db
from models import HCP, Interaction
from schemas import (
    HCPCreate, HCPResponse,
    InteractionCreate, InteractionResponse, InteractionUpdate,
    ChatMessage, ChatResponse
)
from agent import run_agent

app = FastAPI(title="AI-First CRM HCP Module", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()

# Health check
@app.get("/")
def read_root():
    return {"message": "AI-First CRM HCP Module API", "status": "running"}

# HCP Endpoints
@app.post("/api/hcps", response_model=HCPResponse)
def create_hcp(hcp: HCPCreate, db: Session = Depends(get_db)):
    """Create a new HCP"""
    db_hcp = HCP(**hcp.dict())
    db.add(db_hcp)
    db.commit()
    db.refresh(db_hcp)
    return db_hcp

@app.get("/api/hcps", response_model=List[HCPResponse])
def get_hcps(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all HCPs"""
    hcps = db.query(HCP).offset(skip).limit(limit).all()
    return hcps

@app.get("/api/hcps/{hcp_id}", response_model=HCPResponse)
def get_hcp(hcp_id: int, db: Session = Depends(get_db)):
    """Get a specific HCP"""
    hcp = db.query(HCP).filter(HCP.id == hcp_id).first()
    if not hcp:
        raise HTTPException(status_code=404, detail="HCP not found")
    return hcp

# Interaction Endpoints
@app.post("/api/interactions", response_model=InteractionResponse)
def create_interaction(interaction: InteractionCreate, db: Session = Depends(get_db)):
    """Create a new interaction"""
    db_interaction = Interaction(**interaction.dict())
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction

@app.get("/api/interactions", response_model=List[InteractionResponse])
def get_interactions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all interactions"""
    interactions = db.query(Interaction).offset(skip).limit(limit).all()
    return interactions

@app.get("/api/interactions/{interaction_id}", response_model=InteractionResponse)
def get_interaction(interaction_id: int, db: Session = Depends(get_db)):
    """Get a specific interaction"""
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return interaction

@app.put("/api/interactions/{interaction_id}", response_model=InteractionResponse)
def update_interaction(
    interaction_id: int,
    interaction_update: InteractionUpdate,
    db: Session = Depends(get_db)
):
    """Update an interaction"""
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    update_data = interaction_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(interaction, key, value)
    
    db.commit()
    db.refresh(interaction)
    return interaction

@app.delete("/api/interactions/{interaction_id}")
def delete_interaction(interaction_id: int, db: Session = Depends(get_db)):
    """Delete an interaction"""
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    db.delete(interaction)
    db.commit()
    return {"message": "Interaction deleted successfully"}

@app.get("/api/hcps/{hcp_id}/interactions", response_model=List[InteractionResponse])
def get_hcp_interactions(hcp_id: int, db: Session = Depends(get_db)):
    """Get all interactions for a specific HCP"""
    interactions = db.query(Interaction).filter(Interaction.hcp_id == hcp_id).all()
    return interactions

# Chat/AI Agent Endpoint
@app.post("/api/chat", response_model=ChatResponse)
def chat_with_agent(message: ChatMessage, db: Session = Depends(get_db)):
    """
    Chat with the AI agent to log interactions, get insights, etc.
    This uses LangGraph and the defined tools.
    """
    try:
        response = run_agent(message.message, db)
        return ChatResponse(
            response=response,
            action_taken="Agent processed request"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
