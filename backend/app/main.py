from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return {"status": "Global Space News API running!"}

if __name__ == "__main__":
    app.run(debug=True)
