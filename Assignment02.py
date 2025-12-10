# Discrete Structures (CSCI 220)
# July 2024
# Assignment 2 - Boolean algebra
# Andrew Haller


import inspect
import pandas as pd
from itertools import product
import Assignment01 as as1


def b_not(p):
    return 1 - p


def b_or(p, q):
    return 0 if p == 0 and q == 0 else 1


def b_and(p, q):
    return 1 if p != q else 0


def b_impl(p, q):
    return b_or(b_not(p), q)


def b_xor(p, q):
    return 1 if p == 0 and q == 1 or p == 1 and q == 0 else 0


def f0_false(p, q):
    return 0


def f1_nor(p, q):
    return b_not(b_or(p, q))


def f2_con_imply(p, q):
    return b_not(b_and(p, q))


def f3_not_p(p, q):
    return b_not(p)


def f4_not_imply(p, q):
    return b_not(b_impl(p, q))


def f5_not_q(p, q):
    return b_not(q)


def f6_xor(p, q):
    return b_xor(p, q)


def f7_nand(p, q):
    return b_not(b_and(p, q))


def f8_and(p, q):
    return b_and(p, q)


def f9_xnor(p, q):
    return b_not(b_xor(p, q))


def f10_q(p, q):
    return q


def f11_impl(p, q):
    return b_impl(p, q)


def f12_p(p, q):
    return p


def f13_reverse_impl(p, q):
    return b_or(b_not(q), p)


def f14_or(p, q):
    return p or q


def f15_true(p, q):
    return 1


#[6] Define a function that, using the method discussed in class,
# reverse-engineers a 0/1 boolean table into a function that yields that table's output column.
def rev_engineer(tt, tt_heads, tt_vars, tt_rows, tt_out):
    function = " + ".join(
        ["".join([tt_heads[j] + ("'" if tt.iloc[i][j] == 0 else "") for j in range(tt_vars)]) for i in range(tt_rows) if
         tt_out[i] == 1])
    return function


def boolean_table(f):
    values = [list(x) + [f(*x)] for x in product([0, 1], repeat=f.__code__.co_argcount)]
    return pd.DataFrame(values, columns=(list(f.__code__.co_varnames) + [f.__name__]))


def analyze_boolean_table(f):
    tt = boolean_table(f)
    tt_heads = tt.columns.tolist()
    tt_rows = tt.shape[0]
    tt_cols = tt.shape[1]
    tt_vars = tt_cols - 1
    last_col = tt.iloc[:, tt_vars]
    b = "".join(["1" if last_col[i] == 1 else "0" for i in range(tt_rows)])[::-1]
    print("Name:", f.__name__, as1.func_body(f))
    print("Rows:", tt_rows, "Cols:", tt_cols, "Vars:", tt_vars)
    print("binary equivalent", b)
    print(tt)
    func = rev_engineer(tt, tt_heads, tt_vars, tt_rows, last_col)
    print("Reversed engineering function ", func)
    print()


#[7] Write a function half_adder(x, y) that uses the functions created in Task [1]
# as "gates" and produces the s (sum) and c (carry) outputs per the table in the slides.

def half_adder(p, q):
    c = b_and(p, q)
    s = b_xor(p, q)
    return s, c


def main():
    funcs2 = [f0_false, f1_nor, f2_con_imply, f3_not_p, f4_not_imply, f5_not_q, f6_xor, f7_nand, f8_and, f9_xnor, f10_q,
              f11_impl, f12_p, f13_reverse_impl, f14_or, f15_true]
    for func in funcs2:
        analyze_boolean_table(func)
    inputs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for input in inputs:
        print("input:", input, "Sum, carry", half_adder(*input))


if __name__ == "__main__":
    main()
