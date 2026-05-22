Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# int
int(3)
3
int(5.3)
5
int("jyo")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int("jyo")
ValueError: invalid literal for int() with base 10: 'jyo'
int(5+ij)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(5+ij)
NameError: name 'ij' is not defined. Did you mean: 'id'?
int(true)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
int(flase)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    int(flase)
NameError: name 'flase' is not defined
#float
flaot(3)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    flaot(3)
NameError: name 'flaot' is not defined. Did you mean: 'float'?
int(True)
1
int9Flase)
SyntaxError: unmatched ')'
int(Flase)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    int(Flase)
NameError: name 'Flase' is not defined. Did you mean: 'False'?
>>> int(Flase)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    int(Flase)
NameError: name 'Flase' is not defined. Did you mean: 'False'?
>>> int(False)
0
>>> # float
>>> float(7.8)
7.8
>>> float(3)
3.0
>>> float("hello")
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    float("hello")
ValueError: could not convert string to float: 'hello'
>>> float(3+8j)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    float(3+8j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
>>> # string
>>> string(2)
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    string(2)
NameError: name 'string' is not defined. Did you forget to import 'string'?
>>> string(3.2)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    string(3.2)
NameError: name 'string' is not defined. Did you forget to import 'string'?
>>> # sring
>>> sring(230
dfrfrg