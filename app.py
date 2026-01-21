from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Welcome to Flask CI/CD Lab!"

if __name__ == "__main__":
    app.run(debug=True)
