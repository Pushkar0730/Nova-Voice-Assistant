from flask import Flask, request, jsonify, render_template
from nova_core import process_command

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/command', methods=['POST'])
def handle_command():
    data = request.get_json(silent=True) or {}
    user_command = data.get('command', '')
    response = process_command(user_command)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)