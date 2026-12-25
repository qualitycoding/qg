import sys, math
class F(float): pass
v=[0.1]*10
print(sys.version.split()[0], "float:", sum(v)==1.0, "subclass:", sum(F(x) for x in v)==1.0)
