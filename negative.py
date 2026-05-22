Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> # negative
>>> a="time is very precious"
>>> a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'precious'
>>> a[-21]+a[-20]+a[-19]+a[-18]
'time'
>>> b="vijayavada is a royal city"
>>> a[-25]+a[-24]+a[-23]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    a[-25]+a[-24]+a[-23]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]
IndexError: string index out of range
>>> IndexError: string index out of range
SyntaxError: invalid syntax
>>> a[-25]+a[-24]+a[-23]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a[-25]+a[-24]+a[-23]+a[-22]+a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]
IndexError: string index out of range
>>> b[-25]+b[-24]+b[-23]+b[-22]+b[-21]+b[-20]+b[-19]+b[-18]+b[-17]+b[-16]
'ijayavada '
>>> b[-4]+b[-3]+b[-2]+b[-1]
'city'
