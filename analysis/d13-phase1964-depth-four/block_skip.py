"""Exact signed jumps of a binomial forward-difference state."""


def kernel(offset, degree, modulus):
    """Binomial coefficients reduced after exact integer cancellation."""
    if type(offset) is not int or type(degree) is not int or degree < 0:
        raise ValueError("Expected an integer offset and a nonnegative degree")
    if type(modulus) is not int or modulus <= 1:
        raise ValueError("Expected an integer modulus greater than one")
    limit = min(degree,offset) if offset >= 0 else degree
    coeff = 1
    result = [1]
    for j in range(1,limit+1):
        coeff,remainder = divmod(coeff*(offset-j+1),j)
        if remainder:
            raise ArithmeticError("Binomial coefficient division was inexact")
        result.append(coeff%modulus)
    return result


def jump(state, offset, modulus):
    """Return the difference state after moving by offset positions."""
    if (type(modulus) is not int or modulus <= 1 or not state
            or any(type(x) is not int or not 0<=x<modulus for x in state)):
        raise ValueError("Expected a modulus greater than one and a nonempty canonical state")
    weights = kernel(offset,len(state)-1,modulus)
    if len(weights)==1:
        return list(state)
    r = len(state)-1
    result = []
    for k in range(r):
        acc = state[k]
        for j in range(1,min(len(weights),r-k+1)):
            acc += weights[j]*state[k+j]
        result.append(acc%modulus)
    result.append(state[-1])
    return result


def work(degree, offset):
    """Exact loop counts for the jump and, if forward, repeated unit steps."""
    if type(degree) is not int or degree<0 or type(offset) is not int:
        raise ValueError("Expected a nonnegative degree and integer offset")
    t = min(degree,offset) if offset>=0 else degree
    return dict(kernel_steps=t,weighted_terms=t*(2*degree+1-t)//2,
                output_reductions=degree if t else 0,
                repeated_additions=degree*offset if offset>=0 else None)


def first_strict_win(degree, mul_cost, reduction_cost=0, kernel_cost=0):
    """First positive winning offset in the declared arithmetic-cost model."""
    if (any(type(x) is not int or x<0 for x in (degree,mul_cost,reduction_cost,kernel_cost))
            or mul_cost<1):
        raise ValueError("Nonnegative integer costs and multiplication cost >= 1 required")
    if degree==0:
        return None
    return ((1+mul_cost)*(degree+1))//2+reduction_cost+kernel_cost+1
