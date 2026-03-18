import praw
import asyncio
from models import get_db_session, Question
from config import REDDIT_CONFIG, KEYWORDS
import logging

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

async def start_monitoring(subreddits, keywords):
    """Start monitoring Reddit for blockchain questions"""
    logger.info("Starting Reddit monitor...")
    
    try:
        async with praw.AsyncReddit(**REDDIT_CONFIG) as reddit:
            for subreddit_name in subreddits:
                logger.info(f"Monitoring subreddit: {subreddit_name}")
                subreddit = await reddit.subreddit(subreddit_name)
                
                async for post in subreddit.stream.submissions(skip_existing=True):
                    try:
                        post_content = f"{post.title}\n{post.selftext}".lower()
                        
                        if any(keyword.lower() in post_content for keyword in keywords):
                            logger.info(f"Found matching post: {post.title}")
                            
                            await save_to_db(
                                question_id=post.id,
                                source="reddit",
                                url=post.shortlink,
                                content=f"{post.title}\n{post.selftext}"
                            )
                            
                    except praw.exceptions.APIException as e:
                        logger.warning(f"Reddit API exception: {e}")
                        await asyncio.sleep(30)  # Wait before retrying
                    except Exception as e:
                        logger.error(f"Error processing post: {e}")
                        await asyncio.sleep(10)
    
    except Exception as e:
        logger.error(f"Reddit monitor failed: {e}")
        await asyncio.sleep(60)  # Wait before restarting

if __name__ == "__main__":
    # Test with some subreddits
    test_subreddits = ["cryptocurrency", "blockchain", "ethereum"]
    asyncio.run(start_monitoring(test_subreddits, KEYWORDS))