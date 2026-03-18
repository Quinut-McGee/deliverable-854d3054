import tweepy
import asyncio
from models import get_db_session, Question
from config import TWITTER_BEARER_TOKEN, KEYWORDS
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
    """Start monitoring Twitter for blockchain questions"""
    logger.info("Starting Twitter monitor...")
    
    if not TWITTER_BEARER_TOKEN:
        logger.error("Twitter bearer token not configured")
        return
    
    client = tweepy.AsyncClient(bearer_token=TWITTER_BEARER_TOKEN)
    query = " OR ".join([f'"{kw}"' for kw in keywords]) + " lang:en"
    
    while True:
        try:
            logger.info(f"Searching Twitter with query: {query}")
            
            response = await client.search_recent_tweets(
                query=query,
                max_results=100,
                tweet_fields=['created_at', 'author_id']
            )
            
            if response.data:
                for tweet in response.data:
                    tweet_text = tweet.text.lower()
                    
                    if any(keyword.lower() in tweet_text for keyword in keywords):
                        logger.info(f"Found matching tweet: {tweet.text[:50]}...")
                        
                        await save_to_db(
                            question_id=str(tweet.id),
                            source="twitter",
                            url=f"https://twitter.com/user/status/{tweet.id}",
                            content=tweet.text
                        )
            else:
                logger.info("No matching tweets found in this batch")
            
            # Jittered delay between polls
            delay = random.uniform(15, 30)
            logger.info(f"Waiting {delay:.1f} seconds before next poll...")
            await asyncio.sleep(delay)
            
        except tweepy.TooManyRequests as e:
            logger.warning(f"Twitter rate limit exceeded: {e}")
            await asyncio.sleep(300)  # Wait 5 minutes
            
        except Exception as e:
            logger.error(f"Twitter monitor error: {e}")
            await asyncio.sleep(60)  # Wait before retrying

if __name__ == "__main__":
    asyncio.run(start_monitoring(KEYWORDS))