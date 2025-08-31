from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:rootroot@localhost/contactdb?charset=utf8'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    address = db.Column(db.String(200), nullable=True)

@app.before_request
def create_tables():
    db.create_all()

@app.route('/')
def index():
    contacts = Contact.query.all()
    return render_template("index.html", contacts=contacts)

@app.route('/add', methods=['POST'])
def add():
    name = request.form.get("name")
    phone = request.form.get("phone")
    email = request.form.get("email")
    address = request.form.get("address")

    if name and phone and email:
        new_contact = Contact(name=name, phone=phone, email=email, address=address)
        db.session.add(new_contact)
        db.session.commit()
    return redirect(url_for("index"))

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    contact = Contact.query.get_or_404(id)
    if request.method == "POST":
        contact.name = request.form.get("name")
        contact.phone = request.form.get("phone")
        contact.email = request.form.get("email")
        contact.address = request.form.get("address")
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("update.html", contact=contact)

@app.route('/delete/<int:id>')
def delete(id):
    contact = Contact.query.get_or_404(id)
    db.session.delete(contact)
    db.session.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
