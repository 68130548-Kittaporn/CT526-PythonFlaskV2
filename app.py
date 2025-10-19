from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/tech")
def tech():
    return render_template("tech.html")

@app.route("/myid")
def myid():
    return '68130548'

def myfunc(a):
    return ["X" * i for i in range(1, a + 1)]

@app.route('/draw/<int:number>')
def draw(number):
    result_list = myfunc(number)
    return  render_template("draw.html" , result = result_list)

@app.route('/sum/<xx>/<yy>')
def sum_route(xx, yy):
    try:
        num_xx = int(xx)
        num_yy = int(yy)
        zz = num_xx + num_yy
        return f"The result of sum between {num_xx} and {num_yy} is {zz}"
    
    except ValueError:
        return "You are using miss data type for operation"
    
@app.route('/concat/<xx>/<yy>')
def concat_route(xx, yy):
    xxyy = xx + yy
    return f"The result of concatenate between {xx} and {yy} is {xxyy}"

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')