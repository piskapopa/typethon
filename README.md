Модуль Typethon позволяет легко создавать константы и статически типизированные объекты, используя специально созданные классы. 

Конмтанты:
* Чтобы создать константу, необходимо написать код: <br/>
`[Имя] = Const([Значение])`
* Чтобы получить значение константы, необходимо написать код `[Имя].val`:
~~~
>>> import typethon as t
>>> puk = t.Const(5)
>>> puk.val
5
>>> puk
<typethon.Const object at 0x00000220253392B0>
~~~
* Если попытаться присвоить другое значение значению константы, то программа упадёт:
~~~
>>> import typethon as t
>>> predel = t.Const(9999999999999999)
>>> predel.val = 9999999999999999999999999999
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    predel.val = 9999999999999999999999999999
    ^^^^^^^^^^
  File "C:\typethon\typethon.py", line 15, in __setattr__
    raise TypeError("Const is immutable")
TypeError: Const is immutable
~~~
* Это можно обойти с помощью `__dict__`, но используйте такую возможность, только если это реально необходимо:
~~~
>>> from typethon import *
>>> q = Const(None)
>>> q.__dict__["val"] = "None"
>>> q.val     
'None'
~~~

Статически типизованные объекты:
Они вам понадобятся реже, чем константы. <br/>
* Чтобы создать такой объект: `[Имя] = StatType([Значение])`
* Как и с константами, чтобы получить значение, надо написать `[Имя].val`.
* Значение статически типизированных объектов можно изменять, но оно должно быть такого же типа, как и изначальное:
~~~
>>> from typethon import *
>>> r = StatType(10)
>>> r.val = 11
>>> r.val = "11"
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    r.val = "11"
    ^^^^^
  File "C:\typethon\typethon.py", line 9, in __setattr__
    raise TypeError("Class of StatType object don't should change")
TypeError: Class of StatType object don't should change
~~~
* Вместо `type([Имя].val)` можно использовать `[Имя].typ`:
~~~
>>> r.typ
<class 'int'>
~~~
* Чтобы обойти ограничения, нужно изменить `[Имя].typ`:
~~~
>>> r = StatType(10)
>>> r.typ = str
>>> r.typ
<class 'str'>
>>> r.val = "11"
>>> r.val
'11'
>>> r.val = "hello"
>>> r.val
'hello'
~~~

На этом мы завершили это руководство. Теперь добавляйте файл typethon.py в свои проекты и импортируйте его.