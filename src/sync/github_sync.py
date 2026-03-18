from git import Repo
import os
from config import GITHUB_REPO_PATH
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def sync_to_github(question):
    """Commit approved draft to GitHub repository"""
    try:
        if not GITHUB_REPO_PATH:
            logger.error("GitHub repo path not configured")
            return False
        
        repo = Repo(GITHUB_REPO_PATH)
        
        # Create drafts directory if it doesn't exist
        drafts_dir = os.path.join(GITHUB_REPO_PATH, "drafts")
        os.makedirs(drafts_dir, exist_ok=True)
        
        # Create markdown file
        filename = f"drafts/{question.question_id}.md"
        filepath = os.path.join(GITHUB_REPO_PATH, filename)
        
        with open(filepath, "w") as f:
            f.write(question.draft_content)
        
        # Stage and commit
        repo.git.add(filename)
        repo.git.commit("-m", f"Approved: {question.question_id} from {question.source}")
        
        # Push to remote
        origin = repo.remote(name="origin")
        origin.push()
        
        logger.info(f"Successfully synced {filename} to GitHub")
        return True
        
    except Exception as e:
        logger.error(f"GitHub sync failed: {e}")
        
        # Try to revert the commit if it failed
        try:
            repo.git.reset("--hard", "HEAD^")
        except:
            pass
            
        return False

if __name__ == "__main__":
    # Test with a mock question
    class MockQuestion:
        question_id = "test_123"
        source = "reddit"
        draft_content = "# Test Draft\nThis is a test draft content."
    
    import asyncio
    asyncio.run(sync_to_github(MockQuestion()))