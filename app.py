
from flask import Flask, render_template, request
import os

app = Flask(__name__)

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/preview', methods=['POST'])
def preview():
    data = request.form
    return render_template('preview.html', data=data)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
