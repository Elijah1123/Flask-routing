from flask import Flask

app = Flask(__name__)

# Home route
@app.route('/')
def index():
    return '<h1>Python Operation with Flask Routing and Views</h1>'

# Print a string
@app.route('/print/<string:param>')
def print_string(param):
    print(param)  # This prints to the terminal where Flask is running
    return param

# Count up to a number
@app.route('/count/<int:param>')
def count(param):
    return '\n'.join(str(i) for i in range(param))

# Math operations
@app.route('/math/<int:num1>/<operation>/<int:num2>')
def math(num1, operation, num2):
    if operation == 'add':
        result = num1 + num2
    elif operation == 'sub':
        result = num1 - num2  # fixed: subtraction should be num1 - num2
    elif operation == 'mult':
        result = num1 * num2
    elif operation == 'div':
        if num2 == 0:
            return 'Error: Division by zero'
        result = num1 / num2
    elif operation == 'mod':
        if num2 == 0:
            return 'Error: Modulo by zero'
        result = num1 % num2
    else:
        return 'Invalid operation'
    
    return str(result)

# Run the app
if __name__ == '__main__':
    app.run(port=5555, debug=True)