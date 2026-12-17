"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from Calculator import add, subtract, multiply, divide



def process_calculation(operation, a_text, b_text):
    Op = str(operation).strip()
    a = str(a_text).strip()
    b = str(b_text).strip()

    if Op != "add" and Op != "subtract" and Op != "multiply" and Op != "divide":
        return ("error", None, "UNKNOWN_OPERATION")
    elif not Valid(a) or not Valid(b):
        return ("error", None, "INVALID_NUMBER")
    elif Op == "add":
        return ("OK", add(float(a), float(b)), None)
    elif Op == "subtract":
        return ("OK", subtract(float(a), float(b)), None)
    elif Op == "multiply":
        return ("OK", multiply(float(a), float(b)), None)
    elif Op == "divide":
        if float(b) == 0:
            return ("error", None, "DIVISION_BY_ZERO")
        else:
            return ("OK", divide(float(a), float(b)), None)
        

    raise NotImplementedError("Complete process_calculation for the coursework")

def Valid(num):
    try:
        float(num)
        return True
    except ValueError:
        return False