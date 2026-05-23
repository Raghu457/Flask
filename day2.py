'''
Routing, url_for(),Redirects and URL converters
@ means decorator line

url_for()
-----------
--->This flask function used to dynamically generate urls for routes in flask
--->This avoids hardcoding for URLs
---> Automatically updates URLs if route changes

syntax---> url_for('function_name')

'''

# from flask import Flask, url_for 
# app=Flask(__name__)
# @app.route('/')
# def home():
#     return "Home Page"

# @app.route('/about')
# def about():
#     return "raghu"

# if __name__=='__main__':
#     app.run(debug=True)


'''

dynamic routing
-----------------

URl ---> http://127.0.0.1:5000

--> the dynnamic routing means passing values through the url, flask allows urls to accept variables

'''

# from flask import Flask,url_for
# app=Flask(__name__)
# name="Teja"
# @app.route('/')
# def home():
#     return f"welcome {name}"
# @app.route('/student/<name>')
# def student(name):
#     return f"welcome {name}"

# if __name__=='__main__':
#     app.run(debug=True)


#flask redirect method
# from flask import Flask,url_for,redirect
# app=Flask(__name__)

# @app.route('/')
# def home():
#     return redirect(url_for('student'))
# @app.route('/student')
# def student():
#     return f"welcome to login page"

# if __name__=='__main__':
#     app.run(debug=True)




# from flask import Flask, redirect, url_for
# app = Flask(__name__)


# @app.route('/profile/<username>')
# def profile(username):
#     return f"welcome {username}"

# @app.route('/')
# def home():
#     return redirect(url_for('profile',username = 'raghu'))

# if __name__ == '__main__':
#     app.run(debug=True)



'''
Flask
-------
-->Flask is lightweight web framework used to build web applications using python
-->also called as micro web framework

'''

'''
URL converters
------------------
1.IntConverter
------------------



'''

from flask import Flask,redirect,url_for
app=Flask(__name__)
@app.route('/marks/<int:score>')
def marks(score):
    return f"Marks ={score}"

@app.route('/')
def home():
    return redirect(url_for('Marks',score=100))
if __name__=='__main__':
    app.run(debug=True)








