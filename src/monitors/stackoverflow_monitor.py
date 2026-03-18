import aiohttp
import asyncio
from models import get_db_session, Question
from config import KEYWORDS
import logging
import random
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def save_to_db(question_id, source, url, content):
    """Save detected question to database"""
    try:
        session = get_db_session()
        
        # Check if question already exists
        existing = session.query(Question).filter(Question.question_id == question_id).first()
        if existing:
            logger.info(f"Question {question_id} already exists, skipping")
            session.close()
            return
        
        # Create new question
        question = Question(
            question_id=question_id,
            source=source,
            url=url,
            content=content
        )
        
        session.add(question)
        session.commit()
        session.close()
        
        logger.info(f"Saved new question from {source}: {question_id}")
        
    except Exception as e:
        logger.error(f"Error saving to database: {e}")
        session.rollback()
        session.close()

async def start_monitoring(keywords):
    """Start monitoring Stack Overflow for blockchain questions"""
    logger.info("Starting Stack Overflow monitor...")
    
    while True:
        try:
            url = "https://api.stackexchange.com/2.3/questions"
            params = {
                "site": "stackoverflow",
                "order": "desc",
                "sort": "creation",
                "pagesize": 50,
                "fromdate": int(time.time() - 300),  # Last 5 mins
                "tagged": "blockchain",
                "q": " ".join(keywords)
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        
                        if 'items' in data:
                            for item in data['items']:
                                question_title = item['title'].lower()
                                question_body = item.get('body', '').lower()
                                
                                if any(keyword.lower() in question_title or keyword.lower() in question_body for keyword in keywords):
                                    logger.info(f"Found matching question: {item['title']}")
                                    
                                    await save_to_db(
                                        question_id=str(item['question_id']),
                                        source="stackoverflow",
                                        url=item['link'],
                                        content=f"{item['title']}\n{item.get('body', '')}"
                                    )
                        else:
                            logger.info("No questions found in this batch")
                    else:
                        logger.warning(f"Stack Overflow API error: {resp.status}")
            
            # Jittered delay between polls
            delay = random.uniform(30, 60)
            logger.info(f"Waiting {delay:.1f} seconds before next poll...")
            await asyncio.sleep(delay)
            
        except aiohttp.ClientError as e:
            logger.error(f"HTTP client error: {e}")
            await asyncio.sleep(60)
            
        except Exception as e:
            logger.error(f"Stack Overflow monitor error: {e}")
            await asyncio.sleep(60)

if __name__ == "__main__":
    asyncio.run(start_monitoring(KEYWORDS))