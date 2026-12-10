import sys
import pytest
from calmsize import size, ByteSize, si

py2 = sys.version_info < (3, 3)

def test_basics():
    assert size(10) == '10B'
    assert size(1024) == '1K'
    assert size(1024 * 1024 * 10) == '10M'

def test_neg():
    assert size(-10) == '-10B'
    assert size(-1024) == '-1K'
    assert size(-1024 * 1024 * 10) == '-10M'

@pytest.mark.skipif(py2, reason='Annoying eq fails')
def test_format():
    assert '{:.2f}'.format(size(12345678)) == '11.77M'

@pytest.mark.skipif(py2, reason='Annoying eq fails')
def test_round():
    assert size(12345678) == '12M'

def test_compare():
    assert size(-10240) == '-10K'
    with pytest.raises(NotImplementedError) as e:
        size(-10241) < '-10K'
    with pytest.raises(NotImplementedError) as e:
        size(-10241) > '-10K'

    assert size(-10241) < size(-10240)
    assert size(-10241) < -10240
    assert size(-10241) < -10240.888
    assert size(-10241) > -10241.125


def test_compare_across_units():
    assert size(1024 ** 2) > size(1000 * 1024)
    assert size(1000 * 1024) < size(1024 ** 2)
    assert size(-(1024 ** 2)) < size(-1000 * 1024)
    assert not (size(1024 ** 2) == size(1000 ** 2, system=si))
    assert size(1024 ** 2) == size(1024 ** 2, system=si)


def test_compare_with_raw_byte_count():
    assert not (size(1025) == 1)
    assert size(1025) == 1025
    assert size(1025) > 1024
    assert 1024 < size(1025)


def test_compare_preserves_integer_precision():
    count = 2 ** 60
    assert size(count) < size(count + 1)
    assert size(count + 1) == count + 1

