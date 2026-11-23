from functools import partial

def addition(x: int, y: int) -> int:
    return x + y

print(addition(10, 5)) 

g = partial(addition, 5)

print(g(7)) # soll 12 sein

f = partial(g, 15)

print(f()) # soll 20 sein