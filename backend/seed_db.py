from database import init_db, SessionLocal
from models import HCP, Interaction, Product, Material, InteractionType, SentimentType
from datetime import datetime, timedelta

def seed_database():
    """Seed the database with sample data"""
    db = SessionLocal()
    
    try:
        # Check if data already exists
        existing_hcps = db.query(HCP).count()
        if existing_hcps > 0:
            print("Database already contains data. Skipping seed.")
            return
        
        # Create sample HCPs
        hcps = [
            HCP(
                name="Dr. Rajesh Kumar",
                specialty="Cardiology",
                hospital="Apollo Hospital, Delhi",
                email="rajesh.kumar@apollo.com",
                phone="+91-9876543210"
            ),
            HCP(
                name="Dr. Priya Sharma",
                specialty="Oncology",
                hospital="Tata Memorial Hospital, Mumbai",
                email="priya.sharma@tata.com",
                phone="+91-9876543211"
            ),
            HCP(
                name="Dr. Amit Singh",
                specialty="Dermatology",
                hospital="Max Hospital, Gurugram",
                email="amit.singh@max.com",
                phone="+91-9876543212"
            ),
            HCP(
                name="Dr. Sneha Patel",
                specialty="Neurology",
                hospital="Fortis Hospital, Bangalore",
                email="sneha.patel@fortis.com",
                phone="+91-9876543213"
            ),
            HCP(
                name="Dr. Vikram Mehta",
                specialty="Orthopedics",
                hospital="Medanta Hospital, Gurugram",
                email="vikram.mehta@medanta.com",
                phone="+91-9876543214"
            )
        ]
        
        for hcp in hcps:
            db.add(hcp)
        
        db.commit()
        
        # Refresh to get IDs
        for hcp in hcps:
            db.refresh(hcp)
        
        # Create sample interactions
        interactions = [
            Interaction(
                hcp_id=hcps[0].id,
                interaction_type=InteractionType.MEETING,
                date=datetime.now() - timedelta(days=5),
                time="10:30",
                attendees="Dr. Rajesh Kumar, Sales Rep",
                topics_discussed="Discussed new cardiac medication efficacy and clinical trial results",
                materials_shared="Clinical trial brochure, Product samples",
                samples_distributed="CardioMed 10mg x 20 samples",
                sentiment=SentimentType.POSITIVE,
                outcomes="Doctor expressed interest in prescribing to suitable patients",
                follow_up_actions="Schedule follow-up in 2 weeks to discuss patient feedback",
                voice_note_summary="Productive meeting with Dr. Kumar. Showed high interest in CardioMed efficacy data."
            ),
            Interaction(
                hcp_id=hcps[1].id,
                interaction_type=InteractionType.CALL,
                date=datetime.now() - timedelta(days=3),
                time="14:00",
                topics_discussed="Follow-up on oncology drug adverse event reporting",
                sentiment=SentimentType.NEUTRAL,
                outcomes="Discussed safety profile, no major concerns raised",
                follow_up_actions="Send updated safety data sheet",
                voice_note_summary="Routine follow-up call. Dr. Sharma satisfied with current patient outcomes."
            ),
            Interaction(
                hcp_id=hcps[2].id,
                interaction_type=InteractionType.CONFERENCE,
                date=datetime.now() - timedelta(days=10),
                attendees="Multiple dermatologists, pharmaceutical team",
                topics_discussed="Presented new topical treatment for psoriasis at dermatology conference",
                materials_shared="Conference presentation slides, product information",
                sentiment=SentimentType.POSITIVE,
                outcomes="Generated interest from 15+ dermatologists",
                follow_up_actions="Schedule individual meetings with interested doctors",
                voice_note_summary="Successful conference presentation. Strong engagement from attendees."
            ),
            Interaction(
                hcp_id=hcps[3].id,
                interaction_type=InteractionType.MEETING,
                date=datetime.now() - timedelta(days=1),
                time="11:00",
                topics_discussed="Discussion about neurological disorder treatment options",
                sentiment=SentimentType.NEGATIVE,
                outcomes="Doctor raised concerns about side effects reported by patients",
                follow_up_actions="Escalate to medical affairs team, provide detailed safety information",
                voice_note_summary="Challenging meeting. Need to address safety concerns promptly."
            ),
            Interaction(
                hcp_id=hcps[4].id,
                interaction_type=InteractionType.SAMPLE_DROP,
                date=datetime.now(),
                samples_distributed="OrthoRelief gel x 30 samples",
                sentiment=SentimentType.NEUTRAL,
                outcomes="Samples delivered to clinic",
                follow_up_actions="Call next week to check if samples were distributed to patients",
                voice_note_summary="Sample drop completed successfully."
            )
        ]
        
        for interaction in interactions:
            db.add(interaction)
        
        db.commit()
        
        # Create sample products
        products = [
            Product(
                name="CardioMed",
                description="Advanced cardiac medication for hypertension",
                category="Cardiovascular"
            ),
            Product(
                name="OncoTherapy",
                description="Targeted cancer therapy",
                category="Oncology"
            ),
            Product(
                name="DermaCure",
                description="Topical treatment for psoriasis",
                category="Dermatology"
            ),
            Product(
                name="NeuroBalance",
                description="Neurological disorder treatment",
                category="Neurology"
            ),
            Product(
                name="OrthoRelief",
                description="Pain relief gel for joint pain",
                category="Orthopedics"
            )
        ]
        
        for product in products:
            db.add(product)
        
        db.commit()
        
        # Create sample materials
        materials = [
            Material(
                name="Clinical Trial Brochure",
                type="Brochure",
                description="Detailed clinical trial results and efficacy data"
            ),
            Material(
                name="Product Information Leaflet",
                type="PIL",
                description="Patient information leaflet with dosage and safety information"
            ),
            Material(
                name="Safety Data Sheet",
                type="SDS",
                description="Comprehensive safety and adverse event information"
            )
        ]
        
        for material in materials:
            db.add(material)
        
        db.commit()
        
        print("✅ Database seeded successfully!")
        print(f"   - {len(hcps)} HCPs created")
        print(f"   - {len(interactions)} Interactions created")
        print(f"   - {len(products)} Products created")
        print(f"   - {len(materials)} Materials created")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("Initializing database...")
    init_db()
    print("Database tables created.")
    
    print("\nSeeding database with sample data...")
    seed_database()
