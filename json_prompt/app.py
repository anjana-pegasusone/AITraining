#build urls dynamically
#varialble rules and url building

from flask import Flask, url_for, redirect
app = Flask(__name__)

@app.route('/') 
def welcome():
    return 'Hello, World! Welcome' 

@app.route('/success/<int:score>')
def success(score):
    return  '<html><body> <h1>The person has passed and the score is </body </html>' + str(score) 

@app.route('/fail/<int:score>')
def fail(score):
    return 'The person has failed and the score is ' + str(score)

@app.route('/results/<int:marks>')
def results(marks):
    result = ''
    if marks < 50:
        result = 'failed '
    else:
        result = 'success! '
    return result

@app.route('/resultss/<int:marks>')
def resultss(marks):
    var = ''
    if marks < 50:
        var = 'fail'
    else:
        var = 'success'
    return redirect(url_for(var, score = marks)) 


if __name__ == '__main__':
    app.run(debug = True) # automatically restart webserver on saving 


#https://www.youtube.com/watch?v=CEyymB-vta8&list=PLZoTAELRMXVPBaLN3e-uoVRR9hlRFRfUc&index=4