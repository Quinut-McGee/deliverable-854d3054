from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import get_db_session, Question
from draft_engine.generate_draft import generate_draft
import asyncio
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="NEAR Bot Dashboard", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/questions")
async def get_questions():
    """Get all questions with their status"""
    try:
        session = get_db_session()
        questions = session.query(Question).order_by(Question.created_at.desc()).all()
        
        result = []
        for question in questions:
            result.append({
                "id": question.question_id,
                "source": question.source,
                "url": question.url,
                "content": question.content,
                "draft": question.draft_content,
                "status": question.status,
                "created_at": question.created_at.isoformat() if question.created_at else None
            })
        
        session.close()
        return result
        
    except Exception as e:
        logger.error(f"Error fetching questions: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/generate_draft/{question_id}")
async def generate_draft_endpoint(question_id: str):
    """Generate a draft for a specific question"""
    try:
        session = get_db_session()
        question = session.query(Question).filter(Question.question_id == question_id).first()
        
        if not question:
            session.close()
            raise HTTPException(status_code=404, detail="Question not found")
        
        # Generate draft
        draft = generate_draft(question.content, question.source)
        
        # Update question with draft
        question.draft_content = draft
        session.commit()
        session.close()
        
        return {"status": "draft_generated", "draft": draft}
        
    except Exception as e:
        logger.error(f"Error generating draft: {e}")
        session.rollback()
        session.close()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/approve/{question_id}")
async def approve_question(question_id: str):
    """Approve a question and trigger GitHub sync"""
    try:
        session = get_db_session()
        question = session.query(Question).filter(Question.question_id == question_id).first()
        
        if not question:
            session.close()
            raise HTTPException(status_code=404, detail="Question not found")
        
        if not question.draft_content:
            session.close()
            raise HTTPException(status_code=400, detail="No draft content to approve")
        
        # Update status
        question.status = "approved"
        session.commit()
        session.close()
        
        # Trigger GitHub sync (async)
        asyncio.create_task(trigger_sync(question))
        
        return {"status": "approved", "question_id": question_id}
        
    except Exception as e:
        logger.error(f"Error approving question: {e}")
        session.rollback()
        session.close()
        raise HTTPException(status_code=500, detail=str(e))

async def trigger_sync(question):
    """Trigger GitHub sync for approved question"""
    try:
        from sync.github_sync import sync_to_github
        await sync_to_github(question)
    except Exception as e:
        logger.error(f"Error in GitHub sync: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)