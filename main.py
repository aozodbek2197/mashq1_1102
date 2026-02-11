# 1-mashq
class User:
    pass

u = User()
print(u)
print(type(u))
# 2-mashq
class Lamp:
    pass

l1 = Lamp()
l2 = Lamp()
print(l1 is l2)
# 3-mashq
class User:
    def __init__(self, username, age):
        self.username = username
        self.age = age

u = User("alim", 25)
print(u.username, u.age)
# 4-mashq
class User:
    def __init__(self, username, age=18):
        self.username = username
        self.age = age

u1 = User("sara")
u2 = User("bek", 30)
print(u1.username, u1.age)
print(u2.username, u2.age)
# 5-mashq
class Counter:
    def __init__(self):
        self.value = 0

    def inc(self):
        self.value += 1

c = Counter()
c.inc()
c.inc()
print(c.value)
# 6-mashq
class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

r = Rectangle(3, 4)
print(r.area())
