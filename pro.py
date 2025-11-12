from flask import Flask,  request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'secret_key'


users = {'employee': 'password123'}


@app.route('/create', methods=['GET', 'POST'])
def create():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        new_user = request.form['username']
        new_pass = request.form['password']
        if new_user in users:
            return "User already exists!"
        users[new_user] = new_pass
        return redirect(url_for('read'))


@app.route('/read')
def read():
    if 'username' not in session:
        return redirect(url_for('login'))
# return to teh file for reading the users list
@app.route('/update', methods=['GET', 'POST'])
def update():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        user = request.form['username']
        new_pass = request.form['password']
        if user not in users:
            return "User not found!"
        users[user] = new_pass
        return redirect(url_for('read'))
@app.route('/delete', methods=['GET', 'POST'])
def delete():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        user = request.form['username']
        if user not in users:
            return "User not found!"
        del users[user]
        return redirect(url_for('read'))



if __name__ == '__main__':
    app.run(debug=True)
