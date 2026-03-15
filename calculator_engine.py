import math

# โหมดมุมเริ่มต้น
angle_mode = "DEG"

def set_mode(mode):
    global angle_mode
    angle_mode = mode

def calculate_expression(expression):
    try:
        expression = expression.replace("^", "**")
        expression = expression.replace("%", "/100")

        def sin(x):
            if angle_mode == "DEG":
                return math.sin(math.radians(x))
            return math.sin(x)

        def cos(x):
            if angle_mode == "DEG":
                return math.cos(math.radians(x))
            return math.cos(x)

        def tan(x):
            if angle_mode == "DEG":
                return math.tan(math.radians(x))
            return math.tan(x)

        allowed = {
            "__builtins__": None,
            "pi": math.pi,
            "e": math.e,
            "sqrt": math.sqrt,
            "log": math.log10,
            "sin": sin,
            "cos": cos,
            "tan": tan,
        }

        result = eval(expression, allowed)
        return str(round(result, 10))

    except:
        return "Error"