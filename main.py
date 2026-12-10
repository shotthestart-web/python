def sum_formula(n):
    """"plan:use the formula n*(n+1)//2.No loop."""
    total = n * (n+1)//2
    steps =1
    return total,steps
def sum_loop(n):
    """"Plan:add each student's points,one student at a time."""
    total=0
    steps=0
    for student in range(1, n+1):
        total = total +student
        steps = steps +1
    return total,steps 
def sum_double_loop(n):
    """"Plan: count every single point, one point at a time(a loop inside a loop)"""
    total = 0
    steps = 0
    for student in range(1,n+1):
        for point in range (1,student + 1):
            total =total +1
            steps = steps+1
    return total,steps
n=int(input("how many students are in the contest?"))
print("contest with n=",n,"students (students k earn k points)")
print()
total,steps= sum_formula(n)
print("formula   : total =",total,"steps =",steps)
total,steps = sum_loop(n)
print("loop  : total =",total,"steps =",steps)
total ,steps =sum_double_loop(n)
print("Double loop : total =",total,"step=",steps)
print()
print("same total,different number of steps.")