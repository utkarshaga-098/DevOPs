from flask import Flask,request, render_template

from datetime import datetime
app = Flask(__name__)

@app.route('/')
def home():
    day_of_week = datetime.today().strftime('%A') + datetime.today().strftime('%B') + datetime.today().strftime('%d') + datetime.today().strftime('%Y')
    current_time = datetime.now().strftime('%H:%M:%S')
    return render_template('index.html', day_of_week=day_of_week, current_time=current_time)

# @app.route('/second')
# def second():

#     return 'Welcome to the second page'

@app.route('/api/<name>') #fetch data from url
def name(name):
    # length = len(name)

    result = "Hello " + name + "!"
    return result
    # if length > 5:
    #     return 'Name is too long'

    # else:
    #     return 'Good Name'

@app.route('/add/<a>/<b>') #fetch data from url
def addition(a,b):
    answer = int(a) + int (b)

    result = {
        'ans': answer    #dictionary in python written as that 
    }
    return result

#Fetch data from the JSON:

@app.route('/api/xd')
def name1():
    name = request.values.get('name')
    age = request.values.get('age')

    age = int(age)
    if age > 18:
        return 'Welcome to the site,' + name + '!'
    else:
        return 'Sorry Not Applicable' 
    # result = {
    #     'name' : name,
    #     'age' : age
    # }
    # return result
@app.route('/time')
def time():
    current_time = datetime.now().strftime('%H:%M:%S')
    return current_time

@app.route('/signup', methods=['POST'])
def submit():
    # name = request.form.get('name')

    # print(request.form)
    # return 'Hello ' + name + '!'

    form_data = dict(request.form)

    print(form_data)
    return form_data
if __name__ == '__main__': #app runs through this 

    app.run(debug=True) #from this we dont need to press Ctrl + C again and again it automatically updates 


