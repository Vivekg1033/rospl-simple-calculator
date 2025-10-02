# Python Calculator

A comprehensive command-line calculator built in Python with support for basic arithmetic, advanced mathematical functions, and expression evaluation.

## Features

### Basic Operations
- **Addition** (`+`)
- **Subtraction** (`-`)
- **Multiplication** (`*`)
- **Division** (`/`)
- **Exponentiation** (`**`)
- **Modulo** (`%`)
- **Floor Division** (`//`)

### Advanced Functions
- **Square Root**: `sqrt(number)`
- **Factorial**: `factorial(integer)`
- **Logarithms**: `log(number)` or `log(number, base)`
- **Trigonometric Functions**: 
  - `sin(degrees)`
  - `cos(degrees)`
  - `tan(degrees)`

### Special Features
- **Expression Evaluation**: Enter complex mathematical expressions
- **Mathematical Constants**: Use `pi` and `e` in calculations
- **History Tracking**: View all previous calculations
- **Error Handling**: Comprehensive error checking and user-friendly messages
- **Safe Evaluation**: Secure expression parsing to prevent code injection

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/python-calculator.git
cd python-calculator
```

2. Run the calculator:
```bash
python calculator.py
```

## Usage

### Basic Calculations
```
Enter calculation or command: 5 + 3
Result: 8

Enter calculation or command: 10 * 2.5
Result: 25.0

Enter calculation or command: 2 ** 8
Result: 256
```

### Advanced Functions
```
Enter calculation or command: sqrt(16)
√16.0 = 4.0

Enter calculation or command: factorial(5)
5! = 120

Enter calculation or command: sin(30)
sin(30.0°) = 0.49999999999999994

Enter calculation or command: log(10, 2)
log_2.0(10.0) = 3.321928094887362
```

### Complex Expressions
```
Enter calculation or command: 2 * pi * 5
Result: 31.41592653589793

Enter calculation or command: sqrt(25) + 10 * 2
Result: 25.0

Enter calculation or command: (5 + 3) * 2 ** 3
Result: 64.0
```

### Commands
- `history` - View calculation history
- `clear` - Clear calculation history
- `quit` or `exit` or `q` - Exit the calculator

## Examples

```python
# Import the Calculator class for use in your own projects
from calculator import Calculator

calc = Calculator()

# Use individual methods
result = calc.add(5, 3)
print(result)  # Output: 8

# Evaluate expressions
result = calc.evaluate_expression("2 * pi * 5")
print(result)  # Output: 31.41592653589793

# Check history
print(calc.show_history())
```

## Error Handling

The calculator includes robust error handling for:
- Division by zero
- Square root of negative numbers
- Factorial of negative numbers or non-integers
- Logarithm of non-positive numbers
- Invalid expressions
- Unsupported characters in expressions

## File Structure

```
python-calculator/
│
├── calculator.py          # Main calculator implementation
├── README.md             # This file
└── requirements.txt      # Python dependencies (if any)
```

## Requirements

- Python 3.6 or higher
- Built-in `math` and `operator` modules (no additional dependencies)

## Class Structure

### Calculator Class Methods

- `add(a, b)` - Addition
- `subtract(a, b)` - Subtraction
- `multiply(a, b)` - Multiplication
- `divide(a, b)` - Division with zero checking
- `power(a, b)` - Exponentiation
- `square_root(a)` - Square root calculation
- `factorial(n)` - Factorial calculation
- `logarithm(a, base=e)` - Logarithm with custom base
- `sin(angle_degrees)` - Sine function
- `cos(angle_degrees)` - Cosine function
- `tan(angle_degrees)` - Tangent function
- `evaluate_expression(expression)` - Safe expression evaluation
- `clear_history()` - Clear calculation history
- `show_history()` - Display calculation history

## Security

The calculator uses safe expression evaluation with character filtering to prevent code injection. Only mathematical operators, numbers, parentheses, and approved constants are allowed in expressions.

## Future Enhancements

Potential improvements for future versions:
- GUI interface using tkinter or PyQt
- Scientific notation support
- More trigonometric functions (asin, acos, atan)
- Hyperbolic functions
- Complex number support
- Variable storage and recall
- Graphing capabilities
- Unit conversions

## Contributing

We welcome contributions! To contribute:

1. Fork the repository.
2. Create a new branch: `git checkout -b improve-docs`.
3. Make your changes to documentation or code.
4. Commit your changes with a clear message.
5. Push your branch: `git push origin improve-docs`.
6. Open a Pull Request and describe your changes.

Please adhere to the existing style and keep documentation clear and concise.

## Troubleshooting

- If you encounter "Cannot divide by zero!" error, ensure denominator is not zero.
- For "Cannot calculate square root of negative number!", input only non-negative values.
- Factorial requires a non-negative integer input.
- Use correct syntax for functions, e.g., `sqrt(16)`, `factorial(5)`.

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

Created with ❤️ using Python

## Changelog

### Version 1.0.0
- Initial release
- Basic arithmetic operations
- Advanced mathematical functions
- Expression evaluation
- History tracking
- Comprehensive error handling