# import flask module from Flask
from flask import Flask
from flask import render_template

# create an instance of Flask
# the first argument is the name of the application’s module or package
# this is needed so that Flask knows where to look for resources such as templates and static files
# app is the instance of the Flask class

app = Flask(__name__)
# Define a route for the root URL ("/")
# the route() decorator in Flask is used to bind a function to a specific URL
# when a user accesses the root URL, the ("/") function will be executed
@app.route("/home")
def home():
    #looks in the 'templates' folder for 'home.html' and renders it
    return render_template('home.html')

@app.route("/about")
def about():
    #looks in the 'templates' folder for 'about.html' and renders it
    return render_template('about.html')

@app.route("/contact")
def contact():
    #looks in the 'templates' folder for 'contact.html' and renders it
    return render_template('contact.html')

#@app.route("/user/<username>")
#def show_user_profile(username):
    #looks in the 'templates' folder for 'user.html' and renders it with the provided username
   # return f'<h1>Hello,{username.title()}!</h1><p>Welcome to your personalized profile page.</p>'

@app.route('/user/<username>/')
def show_user(username):
    #pass the 'username' variable to the 'user.html' template and renders it
    return render_template('profile.html', user=username.title())
    
@app.route("/post/<int:post_id>")
def show_post(post_id):
    #looks in the 'templates' folder for 'post.html' and renders it with the provided post_id
    return f'<h2>Post # {post_id}</h2><p>This is the content of post number {post_id}.</p>'



# this block allows you to run the application directly from the script.
# check if the script is being run directly (not imported as a module)      
# note in real-world scenario, you might use 'flask run' instead of this block to start the server

if __name__ == "__main__":
    # run the Flask development server
    # debug=True enables debug mode, which provides detailed error messages and auto-reloads the server on code changes
    app.run(debug=True)
