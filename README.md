# ML-Powered Chatbot

A Python application with a Bootstrap frontend that functions as a chatbot capable of generating text or images based on user input.

## Features

- Text generation using GPT-2 model
- Simple image generation based on text prompts
- Responsive Bootstrap UI
- Toggle between text and image generation modes

## Installation

1. Clone this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python app.py
   ```
2. Open your browser and navigate to `http://127.0.0.1:5000/`
3. Type your message and select whether you want a text response or image generation
4. Click "Send" to get a response

## Project Structure

- `app.py`: Main Flask application
- `ml_models.py`: Contains the text and image generation models
- `templates/index.html`: Frontend HTML template
- `static/css/style.css`: Additional CSS styling
- `static/generated_images/`: Directory for storing generated images

## Requirements

See `requirements.txt` for a list of required packages.