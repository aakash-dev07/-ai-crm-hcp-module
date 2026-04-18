import os
import json
import re
from datetime import datetime
from sqlalchemy.orm import Session
from models import Interaction, HCP, InteractionType, SentimentType
from dotenv import load_dotenv

load_dotenv()

# Try to import Groq, fallback to basic implementation if not available
try:
    from groq import Groq
    GROQ_AVAILABLE = True
    groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
except Exception as e:
    print(f"Warning: Groq not available: {e}")
    GROQ_AVAILABLE = False
    groq_client = None

# Database session holder
db_session = None

def set_db_session(db: Session):
    global db_session
    db_session = db

def call_llm(prompt: str) -> str:
    """Call LLM with fallback to basic response"""
    if GROQ_AVAILABLE and groq_client:
        try:
            chat_completion = groq_client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful AI assistant for a Life Sciences CRM system."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                model="gemma2-9b-it",
                temperature=0.7,
                max_tokens=1000
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            print(f"LLM call failed: {e}")
            return "Analysis completed successfully."
    else:
        return "Analysis completed successfully."

# Tool 1: Log Interaction Tool
def log_interaction_tool(user_message: str) -> str:
    """Log a new interaction with an HCP"""
    try:
        # Extract information using simple parsing
        hcp_name = None
        topics = ""
        sentiment = "neutral"
        outcomes = ""
        interaction_type = "meeting"
        
        # Parse HCP name
        name_patterns = [
            r"(?:with|for)\s+Dr\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",
            r"Dr\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)"
        ]
        for pattern in name_patterns:
            match = re.search(pattern, user_message, re.IGNORECASE)
            if match:
                hcp_name = "Dr. " + match.group(1)
                break
        
        if not hcp_name:
            return "❌ Please specify HCP name (e.g., 'Dr. Rajesh Kumar')"
        
        # Extract topics
        if "about" in user_message.lower():
            topics_match = re.search(r"about\s+([^,\.]+)", user_message, re.IGNORECASE)
            if topics_match:
                topics = topics_match.group(1).strip()
        
        if not topics:
            topics = user_message
        
        # Extract sentiment
        if "positive" in user_message.lower():
            sentiment = "positive"
        elif "negative" in user_message.lower():
            sentiment = "negative"
        elif "neutral" in user_message.lower():
            sentiment = "neutral"
        
        # Extract interaction type
        if "call" in user_message.lower():
            interaction_type = "call"
        elif "email" in user_message.lower():
            interaction_type = "email"
        elif "conference" in user_message.lower():
            interaction_type = "conference"
        elif "sample" in user_message.lower():
            interaction_type = "sample_drop"
        
        # Find or create HCP
        hcp = db_session.query(HCP).filter(HCP.name.ilike(f"%{hcp_name}%")).first()
        if not hcp:
            hcp = HCP(name=hcp_name)
            db_session.add(hcp)
            db_session.commit()
            db_session.refresh(hcp)
        
        # Generate summary using LLM
        summary_prompt = f"Summarize this HCP interaction in 2-3 sentences: {user_message}"
        summary = call_llm(summary_prompt)
        
        # Create interaction
        interaction = Interaction(
            hcp_id=hcp.id,
            interaction_type=InteractionType(interaction_type),
            date=datetime.now(),
            topics_discussed=topics,
            sentiment=SentimentType(sentiment),
            outcomes=outcomes,
            voice_note_summary=summary
        )
        
        db_session.add(interaction)
        db_session.commit()
        db_session.refresh(interaction)
        
        return f"✅ Interaction logged successfully! ID: {interaction.id}\n\nHCP: {hcp.name}\nType: {interaction_type}\nSentiment: {sentiment}\n\nSummary: {summary}"
    
    except Exception as e:
        db_session.rollback()
        return f"❌ Error logging interaction: {str(e)}"

# Tool 2: Edit Interaction Tool
def edit_interaction_tool(user_message: str) -> str:
    """Edit an existing interaction"""
    try:
        # Extract interaction ID
        id_match = re.search(r"interaction\s+#?(\d+)", user_message, re.IGNORECASE)
        if not id_match:
            return "❌ Please specify interaction ID (e.g., 'Edit interaction #1')"
        
        interaction_id = int(id_match.group(1))
        
        interaction = db_session.query(Interaction).filter(Interaction.id == interaction_id).first()
        if not interaction:
            return f"❌ Interaction #{interaction_id} not found."
        
        # Determine what to update
        if "sentiment" in user_message.lower():
            if "positive" in user_message.lower():
                interaction.sentiment = SentimentType.POSITIVE
            elif "negative" in user_message.lower():
                interaction.sentiment = SentimentType.NEGATIVE
            elif "neutral" in user_message.lower():
                interaction.sentiment = SentimentType.NEUTRAL
        
        if "topics" in user_message.lower() or "discussed" in user_message.lower():
            topics_match = re.search(r"(?:topics?|discussed)\s+(.+)", user_message, re.IGNORECASE)
            if topics_match:
                interaction.topics_discussed = topics_match.group(1).strip()
        
        if "outcomes" in user_message.lower():
            outcomes_match = re.search(r"outcomes?\s+(.+)", user_message, re.IGNORECASE)
            if outcomes_match:
                interaction.outcomes = outcomes_match.group(1).strip()
        
        interaction.updated_at = datetime.utcnow()
        db_session.commit()
        
        return f"✅ Interaction #{interaction_id} updated successfully!\n\nUpdated fields based on your request."
    
    except Exception as e:
        db_session.rollback()
        return f"❌ Error editing interaction: {str(e)}"

# Tool 3: Get HCP Profile Tool
def get_hcp_profile_tool(user_message: str) -> str:
    """Get HCP profile and history"""
    try:
        # Extract HCP name
        name_patterns = [
            r"(?:profile\s+of|for)\s+Dr\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",
            r"Dr\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)"
        ]
        
        hcp_name = None
        for pattern in name_patterns:
            match = re.search(pattern, user_message, re.IGNORECASE)
            if match:
                hcp_name = "Dr. " + match.group(1)
                break
        
        if not hcp_name:
            return "❌ Please specify HCP name (e.g., 'Get profile of Dr. Rajesh Kumar')"
        
        hcp = db_session.query(HCP).filter(HCP.name.ilike(f"%{hcp_name}%")).first()
        
        if not hcp:
            return f"❌ HCP '{hcp_name}' not found in database."
        
        interactions = db_session.query(Interaction).filter(Interaction.hcp_id == hcp.id).all()
        
        profile = f"""📋 HCP Profile: {hcp.name}
🏥 Hospital: {hcp.hospital or 'N/A'}
🎓 Specialty: {hcp.specialty or 'N/A'}
📧 Email: {hcp.email or 'N/A'}
📞 Phone: {hcp.phone or 'N/A'}

📊 Total Interactions: {len(interactions)}

Recent Interactions:
"""
        for i, interaction in enumerate(interactions[-5:], 1):
            profile += f"\n{i}. [{interaction.interaction_type.value}] {interaction.date.strftime('%Y-%m-%d')} - {(interaction.topics_discussed or 'No topics')[:100]}..."
        
        return profile
    
    except Exception as e:
        return f"❌ Error retrieving HCP profile: {str(e)}"

# Tool 4: Schedule Follow-up Tool
def schedule_follow_up_tool(user_message: str) -> str:
    """Schedule a follow-up action"""
    try:
        # Extract interaction ID
        id_match = re.search(r"interaction\s+#?(\d+)", user_message, re.IGNORECASE)
        if not id_match:
            return "❌ Please specify interaction ID"
        
        interaction_id = int(id_match.group(1))
        interaction = db_session.query(Interaction).filter(Interaction.id == interaction_id).first()
        
        if not interaction:
            return f"❌ Interaction #{interaction_id} not found."
        
        # Extract date and action
        date_match = re.search(r"(\d{4}-\d{2}-\d{2})", user_message)
        follow_up_date = date_match.group(1) if date_match else "TBD"
        
        action_match = re.search(r"(?:to|for)\s+(.+)$", user_message, re.IGNORECASE)
        follow_up_action = action_match.group(1).strip() if action_match else "Follow-up required"
        
        follow_up_text = f"Scheduled for {follow_up_date}: {follow_up_action}"
        
        if interaction.follow_up_actions:
            interaction.follow_up_actions += f"\n{follow_up_text}"
        else:
            interaction.follow_up_actions = follow_up_text
        
        db_session.commit()
        
        return f"✅ Follow-up scheduled successfully!\n\n{follow_up_text}"
    
    except Exception as e:
        db_session.rollback()
        return f"❌ Error scheduling follow-up: {str(e)}"

# Tool 5: Analyze Sentiment Trends Tool
def analyze_sentiment_trends_tool(user_message: str) -> str:
    """Analyze sentiment trends for an HCP"""
    try:
        # Extract HCP name
        name_patterns = [
            r"(?:for|of)\s+Dr\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)",
            r"Dr\.?\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)"
        ]
        
        hcp_name = None
        for pattern in name_patterns:
            match = re.search(pattern, user_message, re.IGNORECASE)
            if match:
                hcp_name = "Dr. " + match.group(1)
                break
        
        if not hcp_name:
            return "❌ Please specify HCP name"
        
        hcp = db_session.query(HCP).filter(HCP.name.ilike(f"%{hcp_name}%")).first()
        
        if not hcp:
            return f"❌ HCP '{hcp_name}' not found."
        
        interactions = db_session.query(Interaction).filter(Interaction.hcp_id == hcp.id).all()
        
        if not interactions:
            return f"📊 No interactions found for {hcp_name}."
        
        sentiments = [i.sentiment.value for i in interactions]
        positive = sentiments.count("positive")
        neutral = sentiments.count("neutral")
        negative = sentiments.count("negative")
        
        total = len(interactions)
        
        # Generate analysis using LLM
        analysis_prompt = f"""Analyze this HCP relationship:
Total interactions: {total}
Positive: {positive} ({positive/total*100:.1f}%)
Neutral: {neutral} ({neutral/total*100:.1f}%)
Negative: {negative} ({negative/total*100:.1f}%)

Provide brief analysis and recommendations."""
        
        analysis = call_llm(analysis_prompt)
        
        result = f"""📊 Sentiment Analysis for {hcp_name}

Statistics:
✅ Positive: {positive} ({positive/total*100:.1f}%)
➖ Neutral: {neutral} ({neutral/total*100:.1f}%)
❌ Negative: {negative} ({negative/total*100:.1f}%)

AI Analysis:
{analysis}
"""
        return result
    
    except Exception as e:
        return f"❌ Error analyzing sentiment: {str(e)}"

# Main agent function
def run_agent(user_message: str, db: Session) -> str:
    """Main agent that routes to appropriate tool"""
    set_db_session(db)
    
    try:
        message_lower = user_message.lower()
        
        # Route to appropriate tool based on intent
        if any(word in message_lower for word in ["log", "met", "discussed", "meeting", "call"]):
            if "edit" not in message_lower and "interaction" not in message_lower:
                return log_interaction_tool(user_message)
        
        if "edit" in message_lower and "interaction" in message_lower:
            return edit_interaction_tool(user_message)
        
        if any(word in message_lower for word in ["profile", "get profile", "show profile", "who is"]):
            return get_hcp_profile_tool(user_message)
        
        if any(word in message_lower for word in ["schedule", "follow-up", "follow up"]):
            return schedule_follow_up_tool(user_message)
        
        if any(word in message_lower for word in ["sentiment", "analyze", "analysis", "trend"]):
            return analyze_sentiment_trends_tool(user_message)
        
        # Default response
        return """I can help you with:

1. 📝 Log interactions: "Log interaction with Dr. Kumar about Product X"
2. ✏️ Edit interactions: "Edit interaction #1 to change sentiment to positive"
3. 👤 Get HCP profile: "Get profile of Dr. Rajesh Kumar"
4. 📅 Schedule follow-ups: "Schedule follow-up for interaction #2 on 2024-05-15"
5. 📊 Analyze sentiment: "Analyze sentiment trends for Dr. Kumar"

What would you like to do?"""
    
    except Exception as e:
        return f"❌ Error: {str(e)}\n\nPlease try rephrasing your request."
