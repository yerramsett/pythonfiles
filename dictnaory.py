Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# keys
a={"name":"pooja","yera':2026,"month":1)
   
SyntaxError: unterminated string literal (detected at line 1)
a={"name":"pooja","yera":2026,"month":1)
   
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
a={"name":"pooja","yera":2026,"month":1}
   
a
   
{'name': 'pooja', 'yera': 2026, 'month': 1}
a.key()
   
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    a.key()
AttributeError: 'dict' object has no attribute 'key'. Did you mean: 'keys'?
a.keys()
   
dict_keys(['name', 'yera', 'month'])
# values()
   
a.values()
   
dict_values(['pooja', 2026, 1])
a.items()
   
dict_items([('name', 'pooja'), ('yera', 2026), ('month', 1)])
# upadte()
   
b={"name":"jyo","mobile":8917505999}
   
a.update({"mail":"jyothi@"})
   
>>> a
...    
{'name': 'pooja', 'yera': 2026, 'month': 1, 'mail': 'jyothi@'}
>>> b.update({"mail":"jyothi@"})
...    
>>> b
...    
{'name': 'jyo', 'mobile': 8917505999, 'mail': 'jyothi@'}
>>> {'name': 'jyo', 'mobile': 8917505999, 'mail': 'jyothi@'}
...    
{'name': 'jyo', 'mobile': 8917505999, 'mail': 'jyothi@'}
>>> # setdefault()
...    
>>> a={"city": "vja","state":"ap"}
...    
>>> c=[9,1,5,2,8,4,6,3,7,0]
...    
>>> d=[0,1,2,3,4,5,6,7,8,9,]
...    
>>> c.difference_update(b)
...    
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    c.difference_update(b)
AttributeError: 'list' object has no attribute 'difference_update'
>>> c=[9,1,5,2,8,4,6,3,7,0]
... c.sort()
...    
SyntaxError: multiple statements found while compiling a single statement
>>> c=[9,1,5,2,8,4,6,3,7,0]
...    
>>> c.append([2,3])
...    
>>> c
...    
[9, 1, 5, 2, 8, 4, 6, 3, 7, 0, [2, 3]]
>>> c.sort()
...    
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    c.sort()
TypeError: '<' not supported between instances of 'list' and 'int'
