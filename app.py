from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello from the Containerized Flask App! (Instance ID: 12345)' # Added a placeholder ID for later

if __name__ == '__main__':
    # host='0.0.0.0' is crucial for Docker to expose the port correctly
    app.run(debug=True, host='0.0.0.0', port=5000)
