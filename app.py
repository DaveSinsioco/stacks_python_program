from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    uppercase_result = None
    circle_result = None
    triangle_result = None

    if request.method == 'POST':
        if 'to_uppercase' in request.form:
            text = request.form['text']
            uppercase_result = text.upper()

        elif 'circle_area' in request.form:
            radius = float(request.form['radius'])
            try:
                circle_result = 3.14159 * (radius ** 2)
            except ValueError:
                circle_result = "Invalid input"

        elif 'triangle_area' in request.form:
            base = float(request.form['base'])
            height = float(request.form['height'])
            try:
                triangle_result = 0.5 * base * height
            except ValueError:
                triangle_result = "Invalid input"

    return render_template('index.html', uppercase_result=uppercase_result, circle_result=circle_result, triangle_result=triangle_result)

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/works', methods=['GET', 'POST'])
def works():
    uppercase_result = None
    circle_result = None
    triangle_result = None

    if request.method == 'POST':
        if 'to_uppercase' in request.form:
            text = request.form['text']
            uppercase_result = text.upper()

        elif 'circle_area' in request.form:
            radius = float(request.form['radius'])
            try:
                circle_result = 3.14159 * (radius ** 2)
            except ValueError:
                circle_result = "Invalid input"

        elif 'triangle_area' in request.form:
            base = float(request.form['base'])
            height = float(request.form['height'])
            try:
                triangle_result = 0.5 * base * height
            except ValueError:
                triangle_result = "Invalid input"

    return render_template('works.html', uppercase_result=uppercase_result, circle_result=circle_result, triangle_result=triangle_result)

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == "__main__":
    app.run(debug=True)
