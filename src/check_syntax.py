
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


import ast
import os

def check_syntax(file_path):
    """Check if a Python file has valid syntax"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            source = f.read()
        ast.parse(source)
        return True, "Syntax OK"
    except SyntaxError as e:
        return False, f"Syntax error: {e}"
    except Exception as e:
        return False, f"Error reading file: {e}"

# Check all Python files
python_files = [
    "config.py",
    "models.py", 
    "init_db.py",
    "app.py",
    "monitors/reddit_monitor.py",
    "monitors/twitter_monitor.py",
    "monitors/stackoverflow_monitor.py",
    "draft_engine/generate_draft.py",
    "dashboard/main.py",
    "sync/github_sync.py"
]

print("Checking Python file syntax...")
all_good = True

for file_path in python_files:
    if os.path.exists(file_path):
        valid, message = check_syntax(file_path)
        status = "✓" if valid else "✗"
        print(f"{status} {file_path}: {message}")
        if not valid:
            all_good = False
    else:
        print(f"? {file_path}: File not found")

if all_good:
    print("\n✅ All Python files have valid syntax!")
else:
    print("\n❌ Some files have syntax errors")