def two_loop_in_a_row(n):
    steps = 0
    for i in range(n):
        steps = steps = steps + 1
    for j in range(n):
        steps = steps+1
    return steps

def loop_inside_loop(n):
    steps = 0
    for i in range(n):
        for j in range(n):
            steps = steps + 1
    return steps

def fixed_inner_loop(n):
    steps =0
    for i in range(n):
        for j in range(5):
            steps = steps +1
            return steps
def triangle_loop(n):
    steps = 0
    for i in range(n):
        for j in range (i +1):
            steps = steps + 1
    return steps
shapes = [("two loops in a", two_loop_in_a_row),("loop inside loop",loop_inside_loop),("inner loop run 5 times ",fixed_inner_loop),("inner loop run i +1 times",triangle_loop)]
print("shape                     n=10  n=100  n=1000  100-> Big-o")
for name, shape in shapes :

    steps_10,steps_100, steps_1000 = shape(10), shape(100),shape(1000)
    ratio = steps_1000 / steps_100 if steps_100 > 0 else 0
    if ratio <30:
        label ="o(n)"
    else:
        label = "o(n^2)"
    print(f"{name:<27} {steps_10:>5}{steps_100:>7}{ steps_1000:>9} x{ratio:>7.1f} {label}")
print()
    
print("loops in row add (n + n = 2n).Loops inside loops multiply(n x n ),")
print("unless the inner loop runs a fixes number of times(5 x nis still o(n)).")