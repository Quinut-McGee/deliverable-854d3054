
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


from dashboard.main import app
from fastapi.testclient import TestClient

def test_dashboard_endpoints():
    """Test dashboard API endpoints"""
    client = TestClient(app)
    
    # Test health check
    response = client.get("/")
    assert response.status_code == 404  # No root endpoint, should 404
    
    # Test questions endpoint
    response = client.get("/api/questions")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    
    print("✓ Dashboard endpoints test passed")

if __name__ == "__main__":
    test_dashboard_endpoints()
    print("✅ Dashboard tests completed!")