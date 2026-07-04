from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.fields.numeric import IntegerField
from wtforms.validators import InputRequired, NumberRange
from requests import get

app = Flask(__name__)
app.config['SECRET_KEY'] = 'replace-with-your-own-secret-key'
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movies.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
Bootstrap(app)

db = SQLAlchemy(app)

class Movie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(250), unique=True, nullable=False)
    year = db.Column(db.Integer,nullable=False)
    description = db.Column(db.String(500), nullable=False)
    rating = db.Column(db.Float, nullable=False)
    ranking = db.Column(db.Integer, nullable=False)
    review = db.Column(db.String(250), nullable=False)
    imageurl = db.Column(db.String(100),nullable=False)

class updateForm(FlaskForm):
    new_rating = IntegerField(label="Your Rating out of 10 e.g 7",validators=[InputRequired(),NumberRange(0,10)])
    new_review = StringField(label="Your Review",validators=[InputRequired()])
    submit = SubmitField(label="Submit")

class addMovie(FlaskForm):
    movie_name = StringField("Enter Movie Name",validators=[InputRequired()])
    search = SubmitField(label="Search")

with app.app_context():
    db.create_all()

@app.route("/")
def homePage():
    return render_template("index.html",moviesdata=db.session.query(Movie).order_by(Movie.rating).all())

@app.route('/update/<int:id>',methods=["GET","POST"])
def update(id):
    update_form = updateForm()
    if update_form.validate_on_submit():
        movie_to_update = Movie.query.get(id)
        movie_to_update.rating = update_form.new_rating.data
        movie_to_update.review = update_form.new_review.data
        db.session.commit()
        return redirect(url_for('homePage'))
    return render_template("edit.html",movie = Movie.query.get(id),form=update_form)

@app.route('/delete/<int:id>',methods=["GET"])
def delete(id):
    movie_to_delete = Movie.query.get(id)
    db.session.delete(movie_to_delete)
    db.session.commit()
    return redirect(url_for('homePage'))

@app.route('/add',methods=["POST","GET"])
def add():
    add_form = addMovie()
    if add_form.validate_on_submit():
        data = get(f"https://www.omdbapi.com/?t={add_form.movie_name.data}&apikey=3ca8f512")
        if data['Response'] == "False":
            return redirect(url_for('homePage'))
        return render_template("select.html",movie=data)
    if request.method == "GET":
        return render_template("add.html",form=add_form)
    else:
        return
if __name__ == '__main__':
    app.run(debug=True)
