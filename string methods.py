Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# string methods
# len()
a="codegnan"
len(a)
8
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1
# count
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("twinkle")
2
a.count(t)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.count(t)
NameError: name 't' is not defined
a.count("t")
5
a.count("k")
2
>>> # find a string
>>> a="code"
>>> a[2]
'd'
>>> kn
>>> 
>>> 
>>> 
>>> a.find("e")
3
>>> a.find("c")
0
>>> b="pooja"
>>> a.find("o")
1
>>> b[1:3]
'oo'
>>> #escap sequences
>>> #\n->new line
>>> #\t->tab space
>>> a="name\nmailid\tmobileno\naddress"
>>> print(a)
name
mailid	mobileno
address
>>> # replace
>>> a="wait until you succeed"
>>> a.replace("wait","work")
'work until you succeed'
>>> a="python"
>>> a.upper()
'PYTHON'
>>> # lower()
>>> b="code"
>>> b.lower()
'code'
>>> c="LOWER"
>>> c.lower()
'lower'
>>> d="python cource"
>>> c.capitalize
<built-in method capitalize of str object at 0x000002217BC1E250>
