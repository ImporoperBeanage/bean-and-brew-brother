from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "beanandbrew_secret_key"  # Needed for flash messages

# Mock storage (replace with database later)
orders = []
bookings = []
lessons = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/order', methods=['GET', 'POST'])
def order():
    if request.method == 'POST':
        name = request.form['name']
        drink = request.form['drink']
        size = request.form['size']
        orders.append({'name': name, 'drink': drink, 'size': size})
        flash('Your coffee order has been placed!')
        return redirect(url_for('index'))
    return render_template('order.html')

@app.route('/booking', methods=['GET', 'POST'])
def booking():
    if request.method == 'POST':
        name = request.form['name']
        location = request.form['location']
        date = request.form['date']
        bookings.append({'name': name, 'location': location, 'date': date})
        flash('Your table has been booked!')
        return redirect(url_for('index'))
    return render_template('booking.html')

@app.route('/lessons', methods=['GET', 'POST'])
def lessons_page():
    if request.method == 'POST':
        name = request.form['name']
        date = request.form['date']
        skill = request.form['skill']
        lessons.append({'name': name, 'date': date, 'skill': skill})
        flash('Your baking lesson has been reserved!')
        return redirect(url_for('index'))
    return render_template('lessons.html')

if __name__ == '__main__':
    app.run(debug=True)
