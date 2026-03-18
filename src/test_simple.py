#!/usr/bin/env python3
"""
Simple functionality tests without external dependencies
"""

def test_config_loading():
    """Test that config.py can be imported and has expected structure"""
    print("Testing config loading...")
    
    # Mock environment variables for testing
    import os
    os.environ['REDDIT_CLIENT_ID'] = 'test_id'
    os.environ['REDDIT_CLIENT_SECRET'] = 'test_secret'
    os.environ['TWITTER_BEARER_TOKEN'] = 'test_token'
    
    # Import config
    from config import KEYWORDS, REDDIT_CONFIG
    
    assert isinstance(KEYWORDS, list)
    assert len(KEYWORDS) == 3
    assert "which blockchain" in KEYWORDS
    assert "best blockchain" in KEYWORDS
    assert "recommend blockchain" in KEYWORDS
    
    assert isinstance(REDDIT_CONFIG, dict)
    assert REDDIT_CONFIG['client_id'] == 'test_id'
    assert REDDIT_CONFIG['client_secret'] == 'test_secret'
    assert REDDIT_CONFIG['user_agent'] == 'near-bot/1.0'
    
    print("✓ Config loading test passed")

def test_template_rendering():
    """Test Jinja2 template rendering"""
    print("Testing template rendering...")
    
    from jinja2 import Template
    
    # Load template
    with open("templates/near_recommend.md.j2", "r") as f:
        template_str = f.read()
    
    template = Template(template_str)
    rendered = template.render(
        platform="twitter",
        context="Which blockchain is best?"
    )
    
    assert isinstance(rendered, str)
    assert len(rendered) > 0
    assert "NEAR Protocol" in rendered
    assert "twitter" in rendered
    assert "dApp" in rendered
    
    print("✓ Template rendering test passed")

def test_database_structure():
    """Test database structure without SQLAlchemy"""
    print("Testing database structure...")
    
    import sqlite3
    
    conn = sqlite3.connect("db/monitor.db")
    cursor = conn.cursor()
    
    # Check table exists
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='questions'")
    table_exists = cursor.fetchone()
    assert table_exists is not None
    
    # Check columns
    cursor.execute("PRAGMA table_info(questions)")
    columns = cursor.fetchall()
    column_names = [col[1] for col in columns]
    
    expected_columns = ['question_id', 'source', 'url', 'content', 'draft_content', 'status', 'created_at']
    for col in expected_columns:
        assert col in column_names
    
    conn.close()
    print("✓ Database structure test passed")

if __name__ == "__main__":
    print("Running simple functionality tests...\n")
    
    test_config_loading()
    test_template_rendering()
    test_database_structure()
    
    print("\n✅ All simple tests passed!")