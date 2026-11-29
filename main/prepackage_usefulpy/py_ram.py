from usefulpy import log as ulog

# current dict to 'focus' on, transform and to modify in any project using this code.
def focus(buf):
    global buffer
    buffer = buf

# if log is true, then log. summoned by other functions with x being the logged text.
def if_log(log, x):
    if log:
        ulog.add(str(x), 0)

def format_data():
    buf = buffer
    x = x_length
    x -= 1
    y = 0
    final_output = []
    for i in buf:
        if i == f'x{x}_y{y}':
            final_output.append(f"[{i}: {buf[i]}]\n")
            y += 1
        else:
            final_output.append(f"[{i}: {buf[i]}]─")
    return f'{"".join(final_output)}'

# makes a table of addresses to assign any info to.
def table(text='empty_address', x=2, y=2, log=False):
    global x_length
    global y_length
    x_length = x
    y_length = y
    x_length = int(x_length)
    y_length = int(y_length)
    if x_length > 1024*8 or y_length > 1024*8:
        if_log(log, 'Address length too long (more than 1024*8) and capped to 1024*8.')
        x_length = 1024*8
        y_length = 1024*8
    elif x_length < 1 or y_length < 1:
        x_length = 1
        y_length = 1
        if_log(log, 'Address length too short (less than 1) and set to 1.')
    else:
        dx = 0
        dy = 0
        text = str(text)
        for y in range(y_length):
            for x in range(x_length):
                if_log(log, f"add address x{dx}_y{dy} with info '{text}' to the buffer,")
                buffer[f'x{dx}_y{dy}'] = text
                dx += 1
            dx = 0
            dy += 1
        return format_data()

# edits the specified x or y place with give the given info.
def edit(text='edited', where_x=None, where_y=None, log=False):
    text = str(text)
    for i in buffer:
            buffer[f'x{where_x}_y{where_y}'] = text
    if_log(log, f"edited address: x{where_x}_y{where_y} with info: {text}")
    return format_data()

def col(x=0):
    atext = []
    y = y_length
    dy = 0
    workround = '\n'
    for i in range(y):
        atext.append(buffer[f'x{x}_y{dy}'])
        dy += 1
    return f'[{f"]{workround}[".join(atext)}]'

def row(y=0):
    atext = []
    x = x_length
    dx = 0
    for i in range(x):
        atext.append(buffer[f'x{dx}_y{y}'])
        dx += 1
    return f'[{"][".join(atext)}]'