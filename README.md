
# Engineering Calculator

## Description

The **Engineering Calculator** is a Python desktop application with a graphical user interface (Tkinter) designed for evaluating mathematical formulas using variables. It allows users to enter formulas, assign values to variables, perform calculations, and save/load data.

---

## Requirements

- **Python 3.6+**
- No external dependencies — only standard library modules are used:
  - `tkinter` (GUI)
  - `math` (mathematical functions)
  - `json` (save/load data)
  - `os`

---

## Running the Program

```bash
python calc.py
```

---

## Interface

The application window consists of the following elements:

1. **Formula field** — enter a mathematical expression using variable names.
2. **Variables table** — define variable names and their numeric values.
3. **Variable management buttons:**
   - "Add Variable" — adds a new row (name + value).
   - "Remove Last" — removes the last variable row.
4. **Action buttons:**
   - 🟢 **Calculate** — evaluates the formula and displays the result.
   - 🔵 **Save** — saves the formula, variables, and result to a JSON file.
   - 🟠 **Load** — loads data from a JSON file.
   - 🔴 **Clear All** — resets all fields.
5. **Result field** — displays the computed result.

---

## Supported Functions and Constants

The following mathematical functions can be used in formulas:

| Function       | Description                        |
|----------------|------------------------------------|
| `sin(x)`       | Sine                               |
| `cos(x)`       | Cosine                             |
| `tan(x)`       | Tangent                            |
| `asin(x)`      | Arcsine                            |
| `acos(x)`      | Arccosine                          |
| `atan(x)`      | Arctangent                         |
| `sinh(x)`      | Hyperbolic sine                    |
| `cosh(x)`      | Hyperbolic cosine                  |
| `tanh(x)`      | Hyperbolic tangent                 |
| `sqrt(x)`      | Square root                        |
| `log(x)`       | Natural logarithm                  |
| `log10(x)`     | Base-10 logarithm                  |
| `exp(x)`       | Exponential (e^x)                  |
| `abs(x)`       | Absolute value                     |
| `round(x)`     | Rounding                           |
| `pow(x, y)`    | Power (x^y)                        |
| `fabs(x)`      | Absolute value (float)             |
| `modf(x)`      | Fractional and integer parts       |
| `radians(x)`   | Convert degrees to radians         |
| `degrees(x)`   | Convert radians to degrees         |

**Constants:**

| Constant | Description          |
|----------|----------------------|
| `pi`     | Number π (3.1415…)   |
| `e`      | Number e (2.7182…)   |

---

## Usage Examples

### Example 1: Simple Formula

1. Enter formula: `a + b * c`
2. Add variables:
   - `a` = `10`
   - `b` = `5`
   - `c` = `3`
3. Click "Calculate" → Result: `25`

### Example 2: Trigonometry

1. Enter formula: `sin(a) + cos(b)`
2. Set variables:
   - `a` = `0`
   - `b` = `0`
3. Result: `1.0`

### Example 3: Complex Expression

1. Enter formula: `sqrt(a**2 + b**2)`
2. Set variables:
   - `a` = `3`
   - `b` = `4`
3. Result: `5.0`

### Example 4: Using Constants

1. Enter formula: `2 * pi * r`
2. Set variable:
   - `r` = `5`
3. Result: `31.41592653589793`

---

## Saving and Loading Data

### Saving

1. Enter the formula and variables.
2. Click "Calculate" (optional but recommended).
3. Click "Save".
4. Choose the file location and name (`.json` extension).

Saved file format:

```json
{
    "formula": "sin(a) + b**2 - sqrt(c)",
    "variables": {
        "a": 1.0,
        "b": 2.0,
        "c": 3.0
    },
    "result": 2.412025925
}
```

### Loading

1. Click "Load".
2. Select a previously saved JSON file.
3. The formula, variables, and result will be restored.

---

## Security

Formula evaluation uses Python's `eval()` with an isolated namespace:

- Python built-ins are disabled (`__builtins__ = None`).
- Only whitelisted mathematical functions and constants from `SAFE_NAMESPACE` are available.
- User-defined variables are added to the namespace at evaluation time.

---

## Code Structure

| Method                  | Description                                       |
|-------------------------|---------------------------------------------------|
| `__init__()`            | Initialize UI and variables                       |
| `add_variable()`        | Add a variable row                                |
| `delete_row()`          | Delete a specific variable row                    |
| `remove_last_variable()`| Remove the last variable row                      |
| `get_variables()`       | Read variables from input fields                  |
| `calculate()`           | Evaluate the formula                              |
| `save_data()`           | Save data to a JSON file                          |
| `load_data()`           | Load data from a JSON file                        |
| `clear_all()`           | Clear all fields                                  |

---

## Notes

- Individual variable rows can be deleted using the ✕ button on the right side of each row.
- When loading data, all current variables are replaced with the loaded ones.
- If the result has not been calculated before saving, the program will offer to save only the data (formula and variables) without the result.
