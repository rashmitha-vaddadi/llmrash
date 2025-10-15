from flask import Flask, render_template, request, jsonify
import subprocess

app = Flask(__name__)

def query_phi(prompt):
    """Run Ollama Phi model and return output text"""
    try:
        result = subprocess.run(
            ["ollama", "run", "phi", prompt],
            capture_output=True,
            text=True
        )
        return result.stdout.strip()
    except Exception as e:
        return f"Error: {e}"

@app.route('/')
def home():
    return render_template('chat.html')

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    question = data.get('question', '')
    if not question:
        return jsonify({"answer": "Please type a question!"})
    answer = query_phi(question)
    return jsonify({"answer": answer})

if __name__ == '__main__':
    app.run(debug=True)


