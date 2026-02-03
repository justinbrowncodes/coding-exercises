# Complete the function to properly use stack operations for parenthesis matching
def is_valid_expression(expression):
    stack = []
    print(expression)
    print(stack)
    for char in expression:
        if char in '([{':
            stack.append(char)
            print(expression)
            print(char)
            print(stack)
            continue
        elif char in ')]}':
            # TODO: Determine if the stack is empty OR the last character does
            # not match the corresponding opening character
            if len(stack) == 0 or stack[-1] != char:
                print(expression)
                print(char)
                print(stack)
                return False
            stack.pop()
            print(expression)
            print(char)
            print(stack)
            continue
        # TODO: What to do if the `char` is not a parenthesis?
        print(expression)
        print(char)
        print(stack)
        continue
    # TODO: Check if the stack is empty, indicating that the expression is balanced
    if len(stack) > 0:
        print(expression)
        print(stack)
        return False  # Modify this line appropriately

# Example usage
sample_expression = "([a+b]{c+d})"
print(is_valid_expression(sample_expression))  # Expected output: True

bad_expression = "([a+b]{c+d}))"
print(is_valid_expression(bad_expression))  # Expected output: False
