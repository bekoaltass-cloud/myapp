from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/')
def hello_world():
    return "Hello, World!"


@app.route('/health')
def health():
    return jsonify({"status": "ok"})


@app.route('/greet/<name>')
def greet(name):
    return f"Hello, {name}!"


if __name__ == '__main__':
    app.run(debug=True)


@app.route('/about')
def about():
    return '<h1>About</h1><p>A simple Flask web application.</p>'
