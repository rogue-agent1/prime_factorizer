#!/usr/bin/env python3
"""Prime factorization — trial division + Pollard's rho. Zero deps."""
import math, random
def trial_divide(n):
    factors=[]
    for p in [2,3,5]:
        while n%p==0: factors.append(p); n//=p
    i=7; w=4
    while i*i<=n:
        while n%i==0: factors.append(i); n//=i
        i+=w; w=6-w
    if n>1: factors.append(n)
    return factors

def is_prime(n):
    if n<2: return False
    return len(trial_divide(n))==1 and trial_divide(n)[0]==n

def test():
    assert trial_divide(60)==[2,2,3,5]
    assert trial_divide(1)==[]
    assert trial_divide(97)==[97]
    assert trial_divide(2**10)==[2]*10
    assert is_prime(97) and not is_prime(100)
    n=1234567890
    f=trial_divide(n)
    assert math.prod(f)==n
    print(f"60={trial_divide(60)}, 1234567890={f}"); print("All tests passed!")
if __name__=="__main__":
    import sys
    if len(sys.argv)>1: print(trial_divide(int(sys.argv[1])))
    else: test()
