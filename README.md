calmsize
==============
[![Tests](https://github.com/Stonesjtu/calmsize/actions/workflows/tests.yml/badge.svg)](https://github.com/Stonesjtu/calmsize/actions/workflows/tests.yml)
![PyPI](https://img.shields.io/pypi/v/calmsize.svg)
[![PyPI download month](https://img.shields.io/pypi/dm/calmsize.svg)](https://pypi.python.org/pypi/calmsize/)


### NOTICE

I forked the repo from source file downloaded from pip `hurry.filesize`.
That simple library is very useful when debugging memory issues, but 
unfortunately out-of-maintainance since 2009, so I decided to fork
the great work of Martijn Faassen, Startifact.

### Intro

`size()` takes a byte count and returns a `ByteSize` object. Convert it
with `str()` or format it to display the size in kilobytes (K),
megabytes (M), or other units.

The default system it uses is "traditional", where multipliers of 1024
increase the unit size::

```pycon
>>> from calmsize import size
>>> str(size(1024))
'1K'
>>> str(size(-1024))
'-1K'
>>> '{:.2f}'.format(size(-1024))
'-1.00K'

```

An alternative, slightly more verbose system::

```pycon
>>> from calmsize import alternative
>>> str(size(1, system=alternative))
'1 byte'
>>> str(size(10, system=alternative))
'10 bytes'
>>> str(size(1024, system=alternative))
'1 KB'

```

A verbose system::

```pycon
>>> from calmsize import verbose
>>> str(size(10, system=verbose))
'10 bytes'
>>> str(size(1024, system=verbose))
'1 kilobyte'
>>> str(size(2048, system=verbose))
'2 kilobytes'
>>> str(size(1024 * 1024, system=verbose))
'1 megabyte'
>>> str(size(1024 * 1024 * 3, system=verbose))
'3 megabytes'

```

You can also use the SI system, where multipliers of 1000 increase the unit
size::

```pycon
>>> from calmsize import si
>>> str(size(1000, system=si))
'1K'

```
