'''
chatgpt
--------
Introduction to Flask
What is Flask?

Flask is a Python web framework used to build:

websites
web applications
APIs

It is lightweight and simple.

Using Flask we can:

create webpages
handle URLs
connect databases
build login systems
create REST APIs
Why Flask is called Framework?

A framework provides:

ready-made tools
functions
structure

so developers can build applications faster.

Instead of writing everything from scratch, Flask gives built-in support.

Installing Flask
pip install flask
Basic Flask Program
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome"

if __name__ == '__main__':
    app.run(debug=True)
Explanation of Each Line
1. Import Flask
from flask import Flask
Definition

Importing Flask class from Flask module.

We need this to create web application.

2. Creating Application Object
app = Flask(__name__)
Definition

Creates Flask application instance.

What is __name__?

__name__ is a special Python variable.

Flask uses it to know:

where application is running
where templates/static files exist
3. Route
@app.route('/')
Definition

A route connects URL with a function.

It tells Flask:

When user visits this URL,
run this function.
4. Function
def home():
    return "Welcome"

This function runs when user opens:

http://127.0.0.1:5000/
5. Running Server
app.run(debug=True)
Definition

Starts Flask development server.

What is debug=True?

It:

automatically reloads code changes
shows detailed errors

Useful during development.

What is URL?

URL means:

Uniform Resource Locator

Example:

http://127.0.0.1:5000/
Dynamic Routing

Dynamic routing means:

values can come from URL
Flask passes those values into functions

Example:

@app.route('/student/<name>')
def student(name):
    return f"Welcome {name}"

If URL is:

/student/Teja

Output:

Welcome Teja
URL Converters
Definition

URL converters define:

datatype of URL value
validation of data

Syntax:

<converter:variable>

Example:

<int:id>
Types of URL Converters
Converter	Meaning
string	accepts text
int	accepts integers
float	accepts decimal values
path	accepts complete path
uuid	accepts UUID values
1. String Converter
@app.route('/name/<string:user>')

Example:

/name/Ram

Output:

Ram
2. Integer Converter
@app.route('/marks/<int:score>')

Only integers allowed.

Valid:

/marks/100

Invalid:

/marks/abc

because abc is not integer.

3. Float Converter
@app.route('/price/<float:amount>')

Valid:

/price/99.5
4. Path Converter
@app.route('/path/<path:data>')

Accepts complete path.

Example:

/path/folder/file/test
5. UUID Converter
What is UUID?

UUID means:

Universally Unique Identifier

It is a unique hexadecimal number used for:

user IDs
tokens
database identifiers
session IDs
UUID Format

Example:

550e8400-e29b-41d4-a716-446655440000

Structure:

hexadecimal characters
separated by hyphens
UUID Converter in Flask
@app.route('/marks/<uuid:score>')

Now Flask accepts only UUID values.

Example Program
from flask import Flask
import uuid

app = Flask(__name__)

@app.route('/user/<uuid:id>')
def user(id):
    return f"UUID = {id}"

if __name__ == '__main__':
    app.run(debug=True)
Valid URL
/user/550e8400-e29b-41d4-a716-446655440000
Invalid URL
/user/100

because:

expected → UUID
received → integer

Flask returns:

404 Not Found
redirect()
Definition

redirect() sends user from one URL to another.

Example:

redirect('/home')

Browser automatically opens /home.

url_for()
Definition

url_for() dynamically creates URL using function name.

Example:

url_for('marks',score=100)

Creates:

/marks/100
Why use url_for()?

Advantages:

avoids hardcoding URLs
safer
easy to maintain
Complete Flow Example
from flask import Flask,redirect,url_for

app = Flask(__name__)

@app.route('/marks/<int:score>')
def marks(score):
    return f"Marks = {score}"

@app.route('/')
def home():
    return redirect(url_for('marks',score=100))

if __name__ == '__main__':
    app.run(debug=True)
Execution Flow
User opens "/"
       ↓
home() runs
       ↓
url_for() creates "/marks/100"
       ↓
redirect() sends user there
       ↓
marks(100) executes
       ↓
Output:
Marks = 100
Important Interview Points
Flask
lightweight Python framework
used for web applications and APIs
Route

Connects URL with function.

URL Converter

Validates datatype in URL.

redirect()

Moves user to another URL.

url_for()

Generates dynamic URLs.

UUID

Unique hexadecimal identifier.

Example:

550e8400-e29b-41d4-a716-446655440000


'''

'''
Web
---

-->(WWW) the world wide web is a collection websites and webpages connected to the network  where users can acess these websites using web browsers


web browser
------------
a web browser is a software used to access and display webpages


web Server
-----------
-->A web server stores websites files and sends webpages to users when they request through a browser...


web application
-----------------
-->
A web application is a software that runs and sends inside a browser ans allows user
'''




