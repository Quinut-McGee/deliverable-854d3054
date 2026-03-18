import asyncio
import logging
from monitors.reddit_monitor import start_monitoring as start_reddit_monitor
from monitors.twitter_monitor import start_monitoring as start_twitter_monitor
from monitors.stackoverflow_monitor import start_monitoring as start_stackoverflow_monitor
from config import KEYWORDS
from dashboard.main import app
import uvicorn

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def run_monitors():
    """Run all monitoring services concurrently"""
    reddit_subreddits = ["cryptocurrency", "blockchain", "ethereum", "web3"]
    
    tasks = [
        start_reddit_monitor(reddit_subreddits, KEYWORDS),
        start_twitter_monitor(KEYWORDS),
        start_stackoverflow_monitor(KEYWORDS)
    ]
    
    await asyncio.gather(*tasks)

def run_dashboard():
    """Run the FastAPI dashboard"""
    logger.info("Starting dashboard on http://0.0.0.0:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)

async def main():
    """Main entry point"""
    logger.info("Starting NEAR Bot Monitor...")
    
    # Start monitors in background
    monitor_task = asyncio.create_task(run_monitors())
    
    # Start dashboard (this will block)
    try:
        run_dashboard()
    except KeyboardInterrupt:
        logger.info("Shutting down...")
        monitor_task.cancel()
        try:
            await monitor_task
        except asyncio.CancelledError:
            pass

if __name__ == "__main__":
    asyncio.run(main())