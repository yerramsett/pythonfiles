Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.

a=[2,4.5,"pythin",5+9j,True,False]
print(a)
[2, 4.5, 'pythin', (5+9j), True, False]
type(a)
<class 'list'>

b=7.8
type(b)
<class 'float'>

c=[5]
type(c)
<class 'list'>
# append
a=[3,4,5]
a.aapend(10)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    a.aapend(10)
AttributeError: 'list' object has no attribute 'aapend'. Did you mean: 'append'?
a=[3,4,5]
a.append(10)
SyntaxError: multiple statements found while compiling a single statement
a=[3,4,5]
a.append[10]
SyntaxError: multiple statements found while compiling a single statement
b=[2,4,5]
b.append(10)
b
[2, 4, 5, 10]
c=['python','java','c','c++']
c.append('html')
c
['python', 'java', 'c', 'c++', 'html']
b.append('c','css')
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    b.append('c','css')
TypeError: list.append() takes exactly one argument (2 given)
b.append*
SyntaxError: invalid syntax
b.append(["ht","css"])
b
[2, 4, 5, 10, ['ht', 'css']]
# extend
a=("vij","vzg")
a.extend("hyd","bng")
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    a.extend("hyd","bng")
AttributeError: 'tuple' object has no attribute 'extend'
a=["vij","vzg"]
a.extend("hyd","bng")
SyntaxError: multiple statements found while compiling a single statement
>>> d=["vij","vzg"]
... d.extend("hyd","bng")
SyntaxError: multiple statements found while compiling a single statement
>>> d=["vij","vzg"]
... d.extend["hyd","bng"]
SyntaxError: multiple statements found while compiling a single statement
>>> d.extend(["hyd","bng"])
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    d.extend(["hyd","bng"])
NameError: name 'd' is not defined. Did you mean: 'id'?
>>> # len()
>>> a="code"
>>> len(a)
4
>>> d=["vij","vzg"]
>>> d.extend(["hyd","ban"])
>>> d
['vij', 'vzg', 'hyd', 'ban']
>>> e=[2,4,5,"python"]
>>> e.extend(["python"])
>>> e
[2, 4, 5, 'python', 'python']
>>> e.extend("python")
>>> e
[2, 4, 5, 'python', 'python', 'p', 'y', 't', 'h', 'o', 'n']
>>> # insert()
>>> a=["black","white","red"]
>>> a.insert(1,"pink")
>>> a
['black', 'pink', 'white', 'red']
>>> # index
>>> b=["ds","ai","ml"]
>>> a.index("ml")
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    a.index("ml")
ValueError: 'ml' is not in list
>>> b=["ds","ai","ml
...    
SyntaxError: unterminated string literal (detected at line 1)
