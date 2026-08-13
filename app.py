from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="studentdb"
)

cursor = db.cursor()

# Home Page
@app.route('/')
def index():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    return render_template('index.html', students=students)

# Add Student
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        course = request.form['course']

        sql = "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)"
        values = (name, age, course)

        cursor.execute(sql, values)
        db.commit()

        return redirect('/')

    return render_template('add.html')
# Edit Student
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def edit_student(id):

    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        course = request.form['course']

        sql = "UPDATE students SET name=%s, age=%s, course=%s WHERE id=%s"
        values = (name, age, course, id)

        cursor.execute(sql, values)
        db.commit()

        return redirect('/')

    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()

    return render_template('update.html', student=student)
# Delete Student
@app.route('/delete/<int:id>')
def delete_student(id):
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
