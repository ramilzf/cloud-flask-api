from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/hello", methods=["GET"])
def hello():
    response = {
        "message": "Hello from the Cloud API!",
        "course": "Application and Internet Services",
        "author": "Ramil",
        "student_id": "55394"
    }
    return jsonify(response)

# Render will look for 'app' variable, so we don't need to run app.run() here
# but this block lets you test locally if you want.
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
