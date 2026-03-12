# Simple Flask Web Application

A simple Flask web application with basic routes for demonstration purposes.

## Features

- **Root route (/)**: Returns "Hello, World!" as HTML
- **Health check (/health)**: Returns JSON status response
- **Greeting route (/greet/<name>)**: Returns personalized greeting

## Requirements

- Python 3.x
- Flask
- pytest (for testing)

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

To start the Flask development server:

```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000/`

## Testing

Run the test suite with pytest:

```bash
python -m pytest test_app.py -v
```

## API Endpoints

### GET /
Returns a simple "Hello, World!" message.

### GET /health
Returns a JSON response indicating the application status:
```json
{"status": "ok"}
```

### GET /greet/<name>
Returns a personalized greeting for the provided name.

Example: `/greet/Alice` returns "Hello, Alice!"
