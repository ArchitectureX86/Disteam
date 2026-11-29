buffer = {}

def clearbuf():
    for i in buffer:
        buffer[i] = " "

def iflit(lit):
    if lit<0.33:
        return "."
    elif lit<0.66:
        return "="
    elif lit<1 or lit==1 or lit>1:
        return "@"
    else:
        return "NA"

def redraw(x, y, raw=0):
    dx = 1
    dy = 1
    frame = []
    for i in range(y):
        for i in range(x):
            if dx == x:
                if raw == 1:
                    print("reached limit for drawing along X axis")
                end = '\n'
            else:
                end = ''
            cur = str(buffer[f"x{dx}_y{dy}"])
            frame.append(f"{cur}{end}")
            dx += 1
        dx = 1
        dy += 1
    if raw == 1:
        print(f'X limit multiplied by 1-3 (for cutting off X after its limit):\n{x*1}, {x*2}, {x*3}')
        print(f'\nCLEAN FRAME:\n{frame}')
        print("")
        print(f'\nCLEAN BUFFER:\n{buffer}')
    print("".join(frame))

def draw(lit, x=1, y=1, raw=0, cor=0):
    dx = 1
    dy = 1
    lit = iflit(lit)
    for i in range(y):
        for i in range(x):
            if cor == 1:
                buffer[f"x{dx}_y{dy}"] = f"{dx}"
            else:
                buffer[f"x{dx}_y{dy}"] = str(lit)
            dx += 1
        dy += 1
        dx = 1
    redraw(x, y, raw)

def get(lit, x, y, log=0):
    for i in buffer:
        if i == f"x{x}_y{y}":
            print(f"\n--------\nget test ({i}) valid\n--------\n")
        else:
            if log == 1:
                print(f"invalid: {i}")
    print(f'max-val_({i})')

def edit(lit, ex, ey, x, y, log=0):
    lit = iflit(lit)
    for i in buffer:
        if i == f"x{ex}_y{ey}":
            buffer[f"x{ex}_y{ey}"] = lit
        if log == 1:
            print("log: enabled")
    redraw(x, y)

def cube1(xl, yl, cordx=0, cordy=0, lit=0):
    cordx = cordx*2
    pos = {'x': 0, "y": 0, "z": 0}
    whl = {'x': int(xl), "y": int(yl/2), "z": 0}
    rot = {'x': 0, "y": 0, "z": 0}
    dx = int((x / 2) - (whl['x'] / 2) + cordx+1)
    dy = int((y / 2) - (whl['y'] / 2) + cordy+1)
    for i in range(whl['y']):
        for i in range(whl['x']):
            buffer[f"x{dx}_y{dy}"] = '&'
            dx += 1
        dy += 1
        dx = int((x / 2) - int(whl['x'] / 2) + cordx+1)
    redraw(x, y)

x = 30
y = 15
draw(0.3, x, y, 1)
get(1, 5, 5, 0)
xyz = {'x': 0, "y": 0, "z": 0}
cube1(4, 4, 5, -1, 0.5)
cube1(4, 4, -5, 1, 0.5)
cube1(8, 8, 0, 0, 1)
cube1(4, 4, 4, 4)
cube1(4, 4, 4, 6)
cube1(4, 4, -4, -4)
cube1(4, 4, -2, -4)