from flask import Flask, render_template, request
import json

app = Flask(__name__)

with open('data.json') as f:
    role_data = json.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    skills = request.form['skills'].split(',')
    goal = request.form['goal']

    required_skills = role_data.get(goal, [])
    
    missing = [skill for skill in required_skills if skill not in skills]

    return render_template('result.html', 
                           goal=goal, 
                           missing=missing, 
                           skills=skills)

if __name__ == '__main__':
    app.run(debug=True)