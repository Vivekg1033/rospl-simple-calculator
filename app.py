import math
import operator

class Calculator:
    """A comprehensive calculator class with basic and advanced operations."""
    
    def __init__(self):
        self.history = []
        self.operations = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
            '**': operator.pow,
            '%': operator.mod,
            '//': operator.floordiv
        }
    
    def add(self, a, b):
        """Addition"""
        return a + b
    
    def subtract(self, a, b):
        """Subtraction"""
        return a - b
    
    def multiply(self, a, b):
        """Multiplication"""
        return a * b
    
    def divide(self, a, b):
        """Division with zero check"""
        if b == 0:
            raise ValueError("Cannot divide by zero!")
        return a / b
    
    def power(self, a, b):
        """Exponentiation"""
        return a ** b
    
    def square_root(self, a):
        """Square root"""
        if a < 0:
            raise ValueError("Cannot calculate square root of negative number!")
        return math.sqrt(a)
    
    def factorial(self, n):
        """Factorial (for non-negative integers)"""
        if n < 0 or not isinstance(n, int):
            raise ValueError("Factorial is only defined for non-negative integers!")
        return math.factorial(n)
    
    def logarithm(self, a, base=math.e):
        """Logarithm with specified base (default: natural log)"""
        if a <= 0:
            raise ValueError("Logarithm is only defined for positive numbers!")
        if base == math.e:
            return math.log(a)
        return math.log(a, base)
    
    def sin(self, angle_degrees):
        """Sine (input in degrees)"""
        return math.sin(math.radians(angle_degrees))
    
    def cos(self, angle_degrees):
        """Cosine (input in degrees)"""
        return math.cos(math.radians(angle_degrees))
    
    def tan(self, angle_degrees):
        """Tangent (input in degrees)"""
        return math.tan(math.radians(angle_degrees))
    
    
    def solve_quadratic(self, a, b, c):
        """
        Solve quadratic equation ax^2 + bx + c = 0.
        Returns two roots as a tuple (root1, root2).
        Raises ValueError if roots are complex.
        """
        def validate_number(value):
            if not isinstance(value, (int, float)):
                raise TypeError("Input must be a number")

        validate_number(a)
        validate_number(b)
        validate_number(c)

        discriminant = b**2 - 4*a*c
        if discriminant < 0:
            raise ValueError("Complex roots are not supported")

        root1 = (-b + math.sqrt(discriminant)) / (2 * a)
        root2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return (root1, root2)
    
    def evaluate_expression(self, expression):
        """Safely evaluate mathematical expressions"""
        try:
            # Replace common mathematical constants
            expression = expression.replace('pi', str(math.pi))
            expression = expression.replace('e', str(math.e))
            
            # For safety, only allow certain characters
            allowed_chars = set('0123456789+-*/().% ')
            if not all(c in allowed_chars for c in expression.replace('pi', '').replace('e', '')):
                raise ValueError("Invalid characters in expression!")
            
            result = eval(expression)
            self.history.append(f"{expression} = {result}")
            return result
        except Exception as e:
            raise ValueError(f"Invalid expression: {e}")
    
    def clear_history(self):
        """Clear calculation history"""
        self.history = []
    
    def show_history(self):
        """Display calculation history"""
        if not self.history:
            return "No calculations in history."
        return "\n".join(self.history)

def main():
    """Main calculator interface"""
    calc = Calculator()
    print("🔢 Python Calculator")
    print("=" * 50)
    print("Available operations:")
    print("1. Basic: +, -, *, /, ** (power), % (modulo), // (floor division)")
    print("2. Functions: sqrt, factorial, log, sin, cos, tan")
    print("3. Constants: pi, e")
    print("4. Commands: history, clear, quit")
    print("=" * 50)
    
    while True:
        try:
            user_input = input("\nEnter calculation or command: ").strip().lower()
            
            if user_input in ['quit', 'exit', 'q']:
                print("Thank you for using the calculator!")
                break
            
            elif user_input == 'history':
                print("\nCalculation History:")
                print(calc.show_history())
                continue
            
            elif user_input == 'clear':
                calc.clear_history()
                print("History cleared!")
                continue
            
            elif user_input.startswith('sqrt'):
                try:
                    num = float(user_input.split('(')[1].split(')')[0])
                    result = calc.square_root(num)
                    print(f"√{num} = {result}")
                    calc.history.append(f"√{num} = {result}")
                except (IndexError, ValueError) as e:
                    print("Usage: sqrt(number)")
                continue
            
            elif user_input.startswith('factorial'):
                try:
                    num = int(user_input.split('(')[1].split(')')[0])
                    result = calc.factorial(num)
                    print(f"{num}! = {result}")
                    calc.history.append(f"{num}! = {result}")
                except (IndexError, ValueError) as e:
                    print("Usage: factorial(integer)")
                continue
            
            elif user_input.startswith('log'):
                try:
                    parts = user_input.split('(')[1].split(')')[0].split(',')
                    num = float(parts[0])
                    base = float(parts[1]) if len(parts) > 1 else math.e
                    result = calc.logarithm(num, base)
                    base_str = "e" if base == math.e else str(base)
                    print(f"log_{base_str}({num}) = {result}")
                    calc.history.append(f"log_{base_str}({num}) = {result}")
                except (IndexError, ValueError) as e:
                    print("Usage: log(number) or log(number,base)")
                continue
            
            elif user_input.startswith(('sin', 'cos', 'tan')):
                try:
                    func_name = user_input.split('(')[0]
                    angle = float(user_input.split('(')[1].split(')')[0])
                    
                    if func_name == 'sin':
                        result = calc.sin(angle)
                    elif func_name == 'cos':
                        result = calc.cos(angle)
                    elif func_name == 'tan':
                        result = calc.tan(angle)
                    
                    print(f"{func_name}({angle}°) = {result}")
                    calc.history.append(f"{func_name}({angle}°) = {result}")
                except (IndexError, ValueError) as e:
                    print(f"Usage: {func_name}(angle_in_degrees)")
                continue

            elif user_input.startswith('quadratic'):
                try:
                    # Extract comma separated coefficients between parentheses
                    parts = user_input.split('(')[1].split(')')[0].split(',')
                    if len(parts) != 3:
                        raise ValueError("Please provide exactly three coefficients")

                    a = float(parts[0].strip())
                    b = float(parts[1].strip())
                    c = float(parts[2].strip())

                    roots = calc.solve_quadratic(a, b, c)
                    print(f"Roots of {a}x^2 + {b}x + {c} = 0 are: {roots[0]} and {roots[1]}")
                    calc.history.append(f"quadratic({a}, {b}, {c}) -> {roots}")

                except (IndexError, ValueError, TypeError) as e:
                    print("Usage: quadratic(a, b, c)  where a, b, and c are numbers")
                continue
            
            else:
                # Try to evaluate as a mathematical expression
                result = calc.evaluate_expression(user_input)
                print(f"Result: {result}")
        
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()