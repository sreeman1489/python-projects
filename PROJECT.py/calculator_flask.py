from flask import Flask,request,render_template
app=Flask(__name__)
@app.route('/')
def home():
    return render_template("index.html")
@app.route('/calculator',methods=['POST'])
def calculator():
    num1=float(request.form['num1'])
    num2=float(request.form['num2'])
    choice=request.form['choice']
    if(choice=='add'):
        result=num1+num2
    elif(choice=='subtract'):
        result=num1-num2
    elif (choice == 'multiply'):
        result=num1*num2
    elif (choice == 'division'):
        if(num2!=0):
          result=num1/num2
        else:
            result="ZERO DIVISION ERROR"
    else:
        result="Invalid choice"
    return render_template('index.html',result=result)
if __name__=='__main__':
     app.run(debug=True)
