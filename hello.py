#import flask from Flask
from flask import Flask

#create an instance of Flask
#the first argument is the name of the application’s module or package
#this is needed so that Flask knows where to look for resources such as templates and static files
#app is the instance of the Flask class
#__name__ is a special variable in Python that represents the name of the current module

app = Flask(__name__)

#Define a route for the root URL ("/")
#the route() decorator in Flask is used to bind a function to a specific URL
#when a user accesses the root URL, the ("/") function will be executed

@app.route("/")
def hello():
    #return a simple string as the response
    return '<h1>Welcome to the Home Page!</h1><p>This is a simple Flask web application.</p><p>Navigate to the /about to learn more.</p>'

@app.route("/about")
def about():
    #return a simple string as the response for the about page
    return '<h1>About Page</h1><p>This page provides information about the application.</p>'
    
@app.route("/contact")
def contact():
    #return a simple string as the response for the contact page
    return '<h1>Contact Page</h1><p>This page provides contact information.</p>'
    
#this block allows you to run the application directly from the script.
#check if the script is being run directly (not imported as a module)
#note in real-world scenario, you might use 'flask run' instead of this block to start the server

if __name__ == "__main__":
    #run the Flask development server
    #debug=True enables debug mode, which provides detailed error messages and auto-reloads the server on code changes
    app.run(debug=True)
    
    
