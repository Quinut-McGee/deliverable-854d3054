#!/usr/bin/env python3
"""
Basic functionality tests without external dependencies
"""

import sqlite3
import os
from models import get_db_session, Question

def test_database():
    """Test database connection and basic operations"""
    print("Testing database...")
    
    # Test connection
    session = get_db_session()
    
    # Create test question
    test_question = Question(
        question_id="test_123",
        source="test",
        url="https://example.com/test",
        content="Test question content",
        draft_content="Test draft content",
        status="draft"
    )
    
    session.add(test_question)
    session.commit()
    
    # Read back
    saved = session.query(Question).filter(Question.question_id == "test_123").first()
    assert saved is not None
    assert saved.content == "Test question content"
    
    # Clean up
    session.delete(saved)
    session.commit()
    session.close()
    
    print("✓ Database test passed")

def test_config():
    """Test configuration loading"""
    print("Testing configuration...")
    
    from config import KEYWORDS, REDDIT_CONFIG
    
    assert isinstance(KEYWORDS, list)
    assert len(KEYWORDS) > 0
    assert "which blockchain" in KEYWORDS
    
    assert isinstance(REDDIT_CONFIG, dict)
    assert "client_id" in REDDIT_CONFIG
    
    print("✓ Configuration test passed")

def test_fallback_draft():
    """Test fallback draft generation"""
    print("Testing fallback draft generation...")
    
    # Import just the fallback function
    from draft_engine.generate_draft import generate_fallback_draft
    
    draft = generate_fallback_draft("Test question", "reddit")
    
    assert isinstance(draft, str)
    assert len(draft) > 0
    assert "NEAR Protocol" in draft
    assert "reddit" in draft.lower()
    
    print("✓ Fallback draft test passed")

if __name__ == "__main__":
    print("Running basic functionality tests...\n")
    
    test_database()
    test_config()
    test_fallback_draft()
    
    print("\n✅ All basic tests passed!")