from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<title>SecureShip</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
<div class="container text-center mt-5">
  <h1>SecureShip</h1>
  <p class="lead">Automated DevSecOps CI/CD Pipeline on AWS</p>
  <span class="badge bg-success">App is running</span>
</div>
"""


@app.route("/")
def home():
    return render_template_string(PAGE)


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(port=5000)
