Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> a=[9,1,5,2,8,4,6,3,7,0]
>>> a=a[0:5]
>>> a
[9, 1, 5, 2, 8]
>>> b=[9,1,5,2,8,4,6,3,7,0]
... b=b[5:10]
SyntaxError: multiple statements found while compiling a single statement
>>> b=[9,1,5,2,8,4,6,3,7,0]
>>> b=b[5:10]
>>> b
[4, 6, 3, 7, 0]
>>> c=a+b
>>> print(c)
[9, 1, 5, 2, 8, 4, 6, 3, 7, 0]
>>> a.sort()
>>> a
[1, 2, 5, 8, 9]
>>> b.sort()
>>> b
[0, 3, 4, 6, 7]
>>> c=a+b
>>> c
[1, 2, 5, 8, 9, 0, 3, 4, 6, 7]
>>> c.reverse()
>>> c
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
