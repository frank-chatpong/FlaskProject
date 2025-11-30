from flask import Flask

app = Flask(__name__)


def convert_celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    fahrenheit = celsius * 9 / 5 + 32
    return fahrenheit


@app.route('/')
def hello_world():
    return "<h1>Hello World :)</h1>"


# Multiple routes for same function
@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"


@app.route('/f/<celsius>')
def convert(celsius):
    """Convert Celsius from URL to Fahrenheit and show result."""
    celsius_value = float(celsius)
    fahrenheit_value = convert_celsius_to_fahrenheit(celsius_value)
    return f"{celsius_value}°C is {fahrenheit_value}°F"


if __name__ == '__main__':
    app.run()
