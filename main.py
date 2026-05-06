from flask import Flask
import logging

app = Flask(__name__)

logging.basicConfig(filename='app.log', level=logging.ERROR)

@app.route('/')
def home():
    try:
        x = 10 / 0
        return "OK"
    except Exception as e:
        logging.error(f"Error: {str(e)}")
        return "Error occurred"
