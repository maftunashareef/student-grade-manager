from flask import Flask, render_template_string, request, redirect, jsonify
import grades

app = Flask(__name__)

students = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        grade = request.form['grade']
        try:
            grade = int(grade)
            if not name or grade < 0 or grade > 100:
                return "Invalid input. Please enter a valid name and grade."
            student_id = len(students)
            students.append({'id': student_id, 'name': name, 'grade': grade})
            return render_template_string('''
                <html>
                <head>
                    <title>Student Records</title>
                </head>
                <body>
                    <h1>Student Records</h1>
                    <table>
                        <tr>
                            <th>ID</th>
                            <th>Name</th>
                            <th>Grade</th>
                            <th>Delete</th>
                        </tr>
                        {% for student in students %}
                        <tr>
                            <td>{{ student.id }}</td>
                            <td>{{ student.name }}</td>
                            <td>{{ student.grade }}</td>
                            <td><form method="post" action="/delete/{{ student.id }}">
                                <input type="hidden" name="id" value="{{ student.id }}">
                                <input type="submit" value="Delete">
                            </form></td>
                        </tr>
                        {% endfor %}
                    </table>
                </body>
                </html>
            ''', students=students)
        except ValueError:
            return "Invalid input. Please enter a valid grade."
    return render_template_string('''
        <html>
        <head>
            <title>Student Records</title>
        </head>
        <body>
            <h1>Enter Student Record</h1>
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <input type="submit" value="Submit">
            </form>
        </body>
        </html>
    ''')

@app.route('/average_grade')
def average_grade():
    if not students:
        return "No students registered."
    total_grade = sum(student['grade'] for student in students)
    average_grade = total_grade / len(students)
    return f"Average Grade: {average_grade:.2f}"

@app.route('/highest_grade')
def highest_grade():
    if not students:
        return "No students registered."
    highest_grade = max(student['grade'] for student in students)
    return f"Highest Grade: {highest_grade}"

@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return redirect('/')

@app.route('/registered_students')
def registered_students():
    return f"Registered Students: {len(students)}"

@app.route('/passed_students')
def passed_students():
    passed_students = [student for student in students if grades.get_status(student['grade']) == 'Passed']
    return f"Passed Students: {len(passed_students)}"

@app.route('/failed_students')
def failed_students():
    failed_students = [student for student in students if grades.get_status(student['grade']) == 'Failed']
    return f"Failed Students: {len(failed_students)}"

@app.route('/api/students')
def api_students():
    return jsonify(students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
