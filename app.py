from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():

    return """
    <html>
    <head>
        <title>Student Dashboard</title>
    </head>
    <body>

        <h1>STUDENT SCHOOL DASHBOARD</h1>

        <form action="/report" method="post">

            Name:
            <input type="text" name="name" required><br><br>

            Class:
            <input type="text" name="student_class" required><br><br>

            Roll No:
            <input type="number" name="roll_no" required><br><br>

            Telugu:
            <input type="number" name="telugu" required><br><br>

            Hindi:
            <input type="number" name="hindi" required><br><br>

            English:
            <input type="number" name="english" required><br><br>

            Maths:
            <input type="number" name="maths" required><br><br>

            Science:
            <input type="number" name="science" required><br><br>

            Social:
            <input type="number" name="social" required><br><br>

            <input type="submit" value="Generate Report">

        </form>

    </body>
    </html>
    """


@app.route('/report', methods=['POST'])
def report():

    name = request.form['name']
    student_class = request.form['student_class']
    roll_no = request.form['roll_no']

    telugu = int(request.form['telugu'])
    hindi = int(request.form['hindi'])
    english = int(request.form['english'])
    maths = int(request.form['maths'])
    science = int(request.form['science'])
    social = int(request.form['social'])

    total = (
        telugu +
        hindi +
        english +
        maths +
        science +
        social
    )

    average = total / 6

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    if average >= 35:
        result = "PASS"
    else:
        result = "FAIL"

    return f"""
    <html>
    <head>
        <title>Student Report</title>
    </head>

    <body>

        <h1>STUDENT REPORT CARD</h1>

        <table border="1" cellpadding="10">

            <tr>
                <td>Name</td>
                <td>{name}</td>
            </tr>

            <tr>
                <td>Class</td>
                <td>{student_class}</td>
            </tr>

            <tr>
                <td>Roll No</td>
                <td>{roll_no}</td>
            </tr>

            <tr>
                <td>Telugu</td>
                <td>{telugu}</td>
            </tr>

            <tr>
                <td>Hindi</td>
                <td>{hindi}</td>
            </tr>

            <tr>
                <td>English</td>
                <td>{english}</td>
            </tr>

            <tr>
                <td>Maths</td>
                <td>{maths}</td>
            </tr>

            <tr>
                <td>Science</td>
                <td>{science}</td>
            </tr>

            <tr>
                <td>Social</td>
                <td>{social}</td>
            </tr>

            <tr>
                <td>Total Marks</td>
                <td>{total}</td>
            </tr>

            <tr>
                <td>Average</td>
                <td>{average:.2f}</td>
            </tr>

            <tr>
                <td>Grade</td>
                <td>{grade}</td>
            </tr>

            <tr>
                <td>Result</td>
                <td>{result}</td>
            </tr>

        </table>

        <br>

        <a href="/">
            <button>Enter New Student</button>
        </a>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)