from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 1. THE LOGIN PAGE
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        if email and email.endswith("@hmacademy.org"):
            return redirect(url_for('home'))
    return render_template('login.html')

# 2. THE MAIN MENU
@app.route('/home')
def home():
    return render_template('index.html')

# 3. THE ANNOUNCEMENTS PAGE
@app.route('/announcements')
def announcements():
    return render_template('announcements.html')

# 4. THE EVENTS PAGE
@app.route('/events')
def events():
    return render_template('events.html')

# 5. THE MAP PAGE
@app.route('/map_page')
def map_page():
    return render_template('map_page.html')

if __name__ == '__main__':
    app.run(debug=True)
    # data base configration
    