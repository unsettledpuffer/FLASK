from flask import Flask, render_template

app = Flask(__name__,template_folder="templates")

@app.route("/")

def index():
    
    myName = "hello11347 "
    multiplier = len(myName)
    return render_template("index.html", name=myName, multiply=multiplier)

    

@app.route("/add/<int:number1>/<int:number2>")
def add(number1,number2):
    return str(number1) + "+" + str(number2) + "=" + str(number1+number2) + "<style>*{background-color:lightblue;}</style>" + "<style> *{color:white;}</style>"





app.run(host="0.0.0.0",port=5555, debug=True)