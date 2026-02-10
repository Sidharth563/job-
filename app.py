from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'your_secret_key_here' # Replace with a real secret key in production

# Mock Data
JOBS = [
    {
        "id": 1,
        "title": "Software Engineer",
        "company": "Tech Solutions Inc.",
        "location": "Bangalore",
        "type": "Full-time",
        "posted": "2 days ago",
        "description": "We are looking for a skilled Software Engineer with Python and React experience."
    },
    {
        "id": 2,
        "title": "Data Analyst",
        "company": "DataCorp",
        "location": "Mumbai",
        "type": "Internship",
        "posted": "1 day ago",
        "description": "Join our analytics team to interpret complex data sets."
    },
    {
        "id": 3,
        "title": "Frontend Developer",
        "company": "Creative Web",
        "location": "Remote",
        "type": "Contract",
        "posted": "5 days ago",
        "description": "Build beautiful interfaces using Tailwind CSS and modern JS frameworks."
    }
]

PREP_TOPICS = [
    {"id": "aptitude", "name": "Aptitude", "icon": "fa-calculator", "desc": "Numerical and verbal ability practice."},
    {"id": "technical", "name": "Technical", "icon": "fa-code", "desc": "Core CS concepts like OS, DBMS, and CN."},
    {"id": "hr", "name": "HR Interview", "icon": "fa-user-tie", "desc": "Common HR questions and how to answer them."},
    {"id": "dsa", "name": "DSA", "icon": "fa-sitemap", "desc": "Data Structures and Algorithms problems."}
]

COMPANIES = [
    {
        "id": "tcs",
        "name": "TCS",
        "eligibility": "B.Tech/M.Tech with 60% aggregate.",
        "pattern": "NQT (Cognitive + Programming)",
        "syllabus": "Verbal, Reasoning, Coding (C/C++/Java/Python)"
    },
    {
        "id": "infosys",
        "name": "Infosys",
        "eligibility": "B.E/B.Tech/M.E/M.Tech",
        "pattern": "Online Test (Reasoning, Mathematical, Verbal, Pseudocode, Puzzle)",
        "syllabus": "Arithmetic, Algebra, Geometry, Data Interpretation"
    }
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/jobs')
def jobs():
    return render_template('jobs.html', jobs=JOBS)

@app.route('/preparation')
def preparation():
    return render_template('preparation.html', topics=PREP_TOPICS)

@app.route('/preparation/<topic_id>')
def preparation_detail(topic_id):
    # In a real app, fetch specific content based on topic_id
    topic = next((t for t in PREP_TOPICS if t['id'] == topic_id), None)
    return render_template('preparation_detail.html', topic=topic)

@app.route('/companies')
def companies():
    return render_template('companies.html', companies=COMPANIES)

# Authentication Routes
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Mock login logic - accept any credentials
        session['user'] = request.form.get('email')
        return redirect(url_for('home'))
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        # Mock signup logic
        session['user'] = request.form.get('email')
        return redirect(url_for('home'))
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
