from flask import Flask
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return {
        "message": "DevOps App is running",
        "status": "healthy"
    }

@app.route('/health')
def health():
    return {
        "status": "healthy",
        "timestamp": str(datetime.datetime.now())
    }

@app.route('/metrics')
def metrics():
    return {
        "app": "devops-project",
        "version": "1.0",
        "language": "python"
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
