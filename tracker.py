
def formula_total(n):
    steps = 1
    total = n * n
    return total, steps
def loop_total(n):
    total = 0
    steps = 0
    for lap in range(n):
        total += n  
        steps += 1 
    return total, steps



def point_by_point_total(n):
    total = 0
    steps = 0
    for lap in range(n):
        for point in range(n):
            total += 1  
            steps += 1  
    return total, steps

def run_tracker(n):
    f_total, f_steps = formula_total(n)
    l_total, l_steps = loop_total(n)
    p_total, p_steps = point_by_point_total(n)

    print(f"--- Laps: {n} ---")
    print(f"Formula total = {f_total} steps = {f_steps}")
    print(f"Loop total = {l_total} steps = {l_steps}")
    print(f"Point by point total = {p_total} steps = {p_steps}")
    print(f"Laps: {n} ... steps = {f_steps}, {l_steps} and {p_steps}\n")
run_tracker(5)
run_tracker(50)