
import sys, pytest, collections, collections.abc, urllib3.exceptions, _pytest.pytester, numpy;
collections.Mapping = collections.abc.Mapping;
collections.MutableMapping = collections.abc.MutableMapping;
collections.MutableSet = collections.abc.MutableSet;
collections.Sequence = collections.abc.Sequence;
collections.Callable = collections.abc.Callable;
collections.Iterable = collections.abc.Iterable;
collections.Iterator = collections.abc.Iterator;
urllib3.exceptions.SNIMissingWarning = urllib3.exceptions.DependencyWarning;
pytest.RemovedInPytest4Warning = DeprecationWarning;
_pytest.pytester.Testdir = _pytest.pytester.Pytester;
numpy.PINF = numpy.inf;
numpy.unicode_ = numpy.str_;
numpy.bytes_ = numpy.bytes_;
numpy.float_ = numpy.float64;
numpy.string_ = numpy.bytes_;
numpy.NaN = numpy.nan;


import sqlite3

def test_database_operations():
    """Test basic database operations without ORM"""
    print("Testing database operations...")
    
    conn = sqlite3.connect("db/monitor.db")
    cursor = conn.cursor()
    
    # Test insert
    test_data = (
        "test_123",
        "test_source", 
        "https://example.com/test",
        "Test question content",
        "Test draft content",
        "draft"
    )
    
    cursor.execute("""
        INSERT INTO questions (question_id, source, url, content, draft_content, status)
        VALUES (?, ?, ?, ?, ?, ?)
    """, test_data)
    
    conn.commit()
    
    # Test select
    cursor.execute("SELECT * FROM questions WHERE question_id = ?", ("test_123",))
    result = cursor.fetchone()
    
    assert result is not None
    assert result[0] == "test_123"
    assert result[1] == "test_source"
    assert result[3] == "Test question content"
    
    # Test update
    cursor.execute(
        "UPDATE questions SET status = ? WHERE question_id = ?", 
        ("approved", "test_123")
    )
    conn.commit()
    
    # Verify update
    cursor.execute("SELECT status FROM questions WHERE question_id = ?", ("test_123",))
    status = cursor.fetchone()[0]
    assert status == "approved"
    
    # Clean up
    cursor.execute("DELETE FROM questions WHERE question_id = ?", ("test_123",))
    conn.commit()
    conn.close()
    
    print("✓ Database operations test passed")

def test_config_values():
    """Test config values without importing the module"""
    print("Testing config values...")
    
    # Read config file directly
    with open("config.py", "r") as f:
        config_content = f.read()
    
    # Check if keywords are defined
    assert "KEYWORDS = [" in config_content
    assert "'which blockchain'" in config_content
    assert "'best blockchain'" in config_content
    assert "'recommend blockchain'" in config_content
    
    # Check if REDDIT_CONFIG is defined
    assert "REDDIT_CONFIG = {" in config_content
    assert "client_id" in config_content
    assert "client_secret" in config_content
    assert "user_agent" in config_content
    
    print("✓ Config values test passed")

def test_template_file():
    """Test template file exists and has content"""
    print("Testing template file...")
    
    with open("templates/near_recommend.md.j2", "r") as f:
        template_content = f.read()
    
    assert len(template_content) > 0
    assert "NEAR Protocol" in template_content
    assert "dApp" in template_content
    assert "{{ platform.capitalize() }}" in template_content
    
    print("✓ Template file test passed")

if __name__ == "__main__":
    print("Running core functionality tests...\n")
    
    test_database_operations()
    test_config_values()
    test_template_file()
    
    print("\n✅ All core functionality tests passed!")