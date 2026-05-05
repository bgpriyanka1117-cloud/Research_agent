def calculator(expression):
    """
    Safely evaluate a math expression
    Example: "2 + 3 * 5"
    """

    try:
        # allow only safe characters
        allowed_chars = "0123456789+-*/(). "

        for char in expression:
            if char not in allowed_chars:
                return "Error: Invalid characters in expression"

        result = str(eval(expression))

        return f"Result: {result}"

    except Exception as e:
        return f"Error: {str(e)}"
    
