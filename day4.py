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



Template Inheritence
---------------------
This allows one HTML file to reuse another HTML file

GET --> request.args.get
-------------------------
-->Values Throught URL

POST--> request.form
--------------------
---> Data Submitted from HTML

JSON data -->request..get_json()
---------
--> The structure data sent in API request
'''