Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# slicing
a="simple is better han complex"
a[10:14]
'bett'
a[10:15]
'bette'
a[10:16]
'better'
a[21:27]
'comple'
a[21:28]
'complex'
a[0:6]
'simple'
b="vizag is a city of dessity"
b[0:5]
'vizag'
>>> b[10:13]
' ci'
>>> b[10:14]
' cit'
>>> b=[10:15]
SyntaxError: invalid syntax
>>> b=[11:15]
SyntaxError: invalid syntax
>>> 
>>> # negative
>>> a="work hard until you succecd"
>>> a[-27:24]
'work hard until you succ'
>>> a[-27:-24]
'wor'
>>> a[-27:-22]
'work '
>>> a[-22:-18]
'hard'
>>> a[-17:-12]
'until'
>>> a[-7:-0]
''
>>> 
>>> a[-7:-1]
'succec'
>>> b="beautiful is better than ugly"
>>> a[-7]
's'
>>> a[-7:]
'succecd'
>>> b[-29:-19]
'beautiful '
>>> b[-16:-9]
'better '
>>> b[-9:-5]
'than'
>>> b[-4:]
'ugly'
>>> b[-29:]
'beautiful is better than ugly'
