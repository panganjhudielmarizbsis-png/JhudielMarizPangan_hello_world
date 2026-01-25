from flask import Flask

app= Flask(__name__)
@app.route("/")
def home():
    return "Jhudiel Mariz G. Pangan Hello World!"

if __name__ == "__main__":
    app.run(debug=True)