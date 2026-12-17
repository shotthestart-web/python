def linear_search(item,target):
    """"check items one  by one from the left(the method from the last lesson)."""
    checks = 0
    for i in range(len(item)):
        checks = checks + 1
        if item[i] == target:
            return i,checks
    return -1, checks
def report(checks,low,mid,high, value):
    """"print one round of binary seacrh."""
    print ( "  check",checks,": low =",low,"mid =",mid"high =",high,"value =",value)
def binary_search(item,target, show=False):
    """"Return (index of target or -1,number of checks). item must be sorted."""
    low = 0
    high = len(item) -1
    checks = 0
    while low <= high:
        mid = (low + high )// 2
        checks = checks + 1
        if show:
            report(checks, low ,mid ,high,item[mid])
        if item[mid] == target:
            return mid, checks
        elif item[mid] <target:
            low = mid +1
        else:
            high = mid - 1
            low = mid +1
    elsehigh = mid -1
    return -1,checks
    

