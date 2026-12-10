import doctest

import calmsize.calmsize


def test_readme_examples():
    doctest.testfile('../README.md', raise_on_error=True)


def test_size_examples():
    doctest.testmod(calmsize.calmsize, raise_on_error=True)
