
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


from draft_engine.generate_draft import generate_draft

# Test draft generation
test_question = "Which blockchain is best for dApps with low fees and high scalability?"
test_source = "reddit"

draft = generate_draft(test_question, test_source)
print("Generated draft:")
print("=" * 50)
print(draft)
print("=" * 50)

# Test fallback
test_question2 = ""
draft2 = generate_draft(test_question2, test_source)
print("\nFallback draft (empty input):")
print("=" * 50)
print(draft2)
print("=" * 50)