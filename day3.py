'''
URL converters
------------------
1.IntConverter
------------------

2.FloatConverter
------------------


3.UUID Converter
------------------




'''

# from flask import Flask,redirect,url_for
# app=Flask(__name__)
# @app.route('/marks/<int:score>')
# def marks(score):
#     return f"Marks ={score}"

# @app.route('/')
# def home():
#     return redirect(url_for('marks',score=100))
# if __name__=='__main__':
#     app.run(debug=True)



# from flask import Flask,redirect,url_for
# app=Flask(__name__)
# @app.route('/marks/<float:score>')
# def marks(score):
#     return f"Marks ={score}"

# @app.route('/')
# def home():
#     return redirect(url_for('marks',score=100.12))
# if __name__=='__main__':
#     app.run(debug=True)



# from flask import Flask,redirect,url_for
# app=Flask(__name__)
# @app.route('/marks/<uuid:score>')
# def marks(score):
#     return f"Marks ={score}"

# @app.route('/')
# def home():
#     return redirect(url_for('marks',score="123e4567-e89b-12d3-a456-426614174000"))
# if __name__=='__main__':
#     app.run(debug=True)



'''
HTTP REQUEST METHODS
--------------------
This HTTP request methods are used for communication between a client and a server in web development and APIs.

1.GET request
---------------
-->A GET request is used to retrive data from the server.



from flask import Flask
app=Flask(__name__)
@app.route('/',methods=['GET'])
def home():
    return "This is GET Request"

if __name__=='__main__':
    app.run(debug=True)



2.POST request
-------------------




'''



'''
HTTP Request Methods in Flask

HTTP Request Methods are used for communication between:

Client → Browser/User
Server → Flask application

When a user interacts with a website, the browser sends requests to the server.

Common HTTP Methods
Method	Purpose
GET	Retrieve data
POST	Send/Create data
PUT	Update data
DELETE	Delete data
1. GET Request
Definition

A GET request is used to:

retrieve data from server
read/display information

It does not modify data.

Example Program
from flask import Flask

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return "This is GET Request"

if __name__ == '__main__':
    app.run(debug=True)
Explanation
Route
@app.route('/', methods=['GET'])

means:

URL → /
Allowed request type → GET
Flow
Browser requests webpage
        ↓
GET request sent to Flask server
        ↓
home() function executes
        ↓
Response returned
Output

When user opens:

http://127.0.0.1:5000/

Output:

This is GET Request
Real-life Examples of GET
Opening Google page
Searching products
Viewing profiles
Reading articles
2. POST Request
Definition

A POST request is used to:

send data to server
create/store data

Usually used in:

forms
login pages
registration pages
Example
from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['POST'])
def home():
    return "This is POST Request"

if __name__ == '__main__':
    app.run(debug=True)
Flow of POST
User submits form
       ↓
POST request sent to server
       ↓
Server processes data
       ↓
Response returned
Difference Between GET and POST
GET	POST
Retrieves data	Sends data
Data visible in URL	Data hidden
Less secure	More secure
Used for reading	Used for storing
Example URLs
GET
/search?name=teja

Data appears in URL.

POST

Data sent inside request body, not visible in URL.

Important Interview Point

By default, Flask routes support:

GET

If you want POST:

methods=['POST']

or both:

methods=['GET','POST']
Example of GET + POST Together
@app.route('/', methods=['GET','POST'])

This route can handle both request types.

'''

'''

3. PUT Request
Definition

PUT request is used to update existing data on server.

Example
from flask import Flask

app = Flask(__name__)

@app.route('/update', methods=['PUT'])
def update():
    return "This is PUT Request"

if __name__ == '__main__':
    app.run(debug=True)
Flow of PUT
Client sends updated data
        ↓
Server receives request
        ↓
Existing data updated
        ↓
Response returned
Real-life Examples
Updating profile
Editing password
Updating product details
4. DELETE Request
Definition

DELETE request is used to remove/delete data from server.

Example
from flask import Flask

app = Flask(__name__)

@app.route('/delete', methods=['DELETE'])
def delete():
    return "This is DELETE Request"

if __name__ == '__main__':
    app.run(debug=True)
Flow of DELETE
Client sends delete request
        ↓
Server removes data
        ↓
Response returned
Real-life Examples
Deleting account
Removing product
Deleting comment
Difference Between All Methods
Method	Work
GET	Read data
POST	Create data
PUT	Update data
DELETE	Remove data
CRUD Operations

HTTP methods are related to CRUD operations.

CRUD	HTTP Method
Create	POST
Read	GET
Update	PUT
Delete	DELETE
Combined Example
from flask import Flask

app = Flask(__name__)

@app.route('/get', methods=['GET'])
def get_method():
    return "GET Request"

@app.route('/post', methods=['POST'])
def post_method():
    return "POST Request"

@app.route('/put', methods=['PUT'])
def put_method():
    return "PUT Request"

@app.route('/delete', methods=['DELETE'])
def delete_method():
    return "DELETE Request"

if __name__ == '__main__':
    app.run(debug=True)
Important Interview Points
GET
used for retrieving data
data visible in URL
POST
used for sending data
more secure than GET
PUT
used for updating existing data
DELETE
used for deleting data
Important Note

By default Flask routes support:

GET

For other methods we must specify:

methods=['POST']

or

methods=['PUT']

or

methods=['DELETE']

'''


# from flask import flask
# app=flask(__name__)


'''
GET --> This GET request is used to retrive data from the server
             *Data is Visble


             *Data is Not visiible
POST --> POST request is used to send data to the server
               
PUT--> PUT request is used to update existing data on the server
DELETE -->Delete request is used to delete data from the server



control structures
-----------------
1.Condition

Eg:-
{% if marks >= 35 %}
    <h2> Pass </h2>
{%else%}
     <h2> Fail </h2>
{%end if%}
2.Loops
syntax:-{%Condition or loop %}
{% for item in subjects %}
    <p>{{item}}</
{%end for%}


'''



