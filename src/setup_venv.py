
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


import subprocess
import sys
import os

# Create virtual environment
result = subprocess.run([sys.executable, "-m", "venv", "venv"], capture_output=True, text=True)
print("Virtual environment creation:")
print("STDOUT:", result.stdout)
if result.stderr:
    print("STDERR:", result.stderr)
print("Return code:", result.returncode)

# Activate venv and install dependencies
if os.name == "nt":  # Windows
    pip_path = os.path.join("venv", "Scripts", "pip")
else:  # Unix/Linux
    pip_path = os.path.join("venv", "bin", "pip")

result = subprocess.run([pip_path, "install", "-r", "requirements.txt"], capture_output=True, text=True)
print("\nDependency installation:")
print("STDOUT:", result.stdout)
if result.stderr:
    print("STDERR:", result.stderr)
print("Return code:", result.returncode)