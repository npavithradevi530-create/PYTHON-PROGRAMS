Python 3.12.0 (tags/v3.12.0:0fb18b0, Oct  2 2023, 13:03:39) [MSC v.1935 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
x="welcome to string function"
x=x.title()
x
'Welcome To String Function'
x=x.upper()
x
'WELCOME TO STRING FUNCTION'
x="welcome to String FUNCTION"
x=x.upper()
X
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    X
NameError: name 'X' is not defined. Did you mean: 'x'?
x
'WELCOME TO STRING FUNCTION'
x="welcome to string function"
x=x.lower()
x
'welcome to string function'
x="welcome to String FUNCTION"
x=x.lower()
x
'welcome to string function'
KeyboardInterrupt
x="welcome to String FUNCTION"
x=x.capitalize
x=x.capitalize()
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    x=x.capitalize()
AttributeError: 'builtin_function_or_method' object has no attribute 'capitalize'
x="welcome to String FUNCTION"
x=x.capitalize()
x
'Welcome to string function'
x="welcome to String FUNCTION"
x=x.swapcase()
x
'WELCOME TO sTRING function'
x="welcome to String FUNCTION"
x=x.casefold()
x
'welcome to string function'
x="welcome to String FUNCTION"
x=x.endswith('tion')
x
False
x=x.startswith('wel')
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    x=x.startswith('wel')
AttributeError: 'bool' object has no attribute 'startswith'
x="welcome to String FUNCTION"
x=x.startswith('wel')
x
True
x="welcome to String FUNCTION"
x=x.center(100,'*')
x
'*************************************welcome to String FUNCTION*************************************'
x="welcome to String FUNCTION"
x=x.center('o')
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    x=x.center('o')
TypeError: 'str' object cannot be interpreted as an integer
x=x.count('o')
x
2
x="welcome to string function"
x=x.islower()
x
True
x="welcome to string function"
x=x.isupper()
x
False
x="welcome to string function"
x=x.isalpha()
x
False
n="vanitha"
n=n.isalpha()
n
True
d="1 2 3"
d=d.isnumeric()
d
False
d="123"
d=d.isnumeric()
d
True
a="abc123"
a=a.isalnum()
a
True
a="a b c 123"
a=a.isalnum()
a
False
x="123"
x=x.isdigit()
x
True
x=" 1 2 3"
x=x.isdigit()
x
False
x="welcome to String FUNCTION"
x=x.strip()
x
'welcome to String FUNCTION'
KeyboardInterrupt
x="welcome         to String         FUNCTION                         "
x=x.strip()
x
'welcome         to String         FUNCTION'
x="          welcome to                   String FUNCTION                    "
x=x.strip()
x
'welcome to                   String FUNCTION'
x=x.rstrip()
x
'welcome to                   String FUNCTION'
x=x.lstrip()
x
'welcome to                   String FUNCTION'
x="welcome to String FUNCTION"
x=x.append('nithiya')
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    x=x.append('nithiya')
AttributeError: 'str' object has no attribute 'append'
>>> x=x.removeprefix('wel')
>>> x
'come to String FUNCTION'
>>> x=x.removesuffix('TION')
>>> X
Traceback (most recent call last):
  File "<pyshell#89>", line 1, in <module>
    X
NameError: name 'X' is not defined. Did you mean: 'x'?
>>> x
'come to String FUNC'
>>> x=x.index(4)
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    x=x.index(4)
TypeError: must be str, not int
>>> x=x.index('4')
Traceback (most recent call last):
  File "<pyshell#92>", line 1, in <module>
    x=x.index('4')
ValueError: substring not found
>>> x=x.index("4")
Traceback (most recent call last):
  File "<pyshell#93>", line 1, in <module>
    x=x.index("4")
ValueError: substring not found
>>> x=x.index('m')
>>> x
2
