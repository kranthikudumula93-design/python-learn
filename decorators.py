def sub(a,b):
    print(a-b)

def dec(func):
    def wrapper(x,y):
        if (x<y):
            x,y = y,x
        return func(x,y)
    return wrapper

sub = dec(sub)


sub(2,3)