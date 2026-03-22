
from flask import Blueprint,render_template,request,redirect
from werkzeug.security import generate_password_hash,check_password_hash
from werkzeug.utils import secure_filename
from flask_login import login_user,logout_user,login_required
import os
from app.models import User
from app import db,login_manager
from app.utils import extract_text,analyze_resume

main=Blueprint('main',__name__)

@login_manager.user_loader
def load_user(id): return User.query.get(int(id))

@main.route('/',methods=['GET','POST'])
def login():
    if request.method=='POST':
        u=User.query.filter_by(username=request.form['username']).first()
        if u and check_password_hash(u.password,request.form['password']):
            login_user(u);return redirect('/dashboard')
    return render_template('login.html')

@main.route('/signup',methods=['GET','POST'])
def signup():
    if request.method=='POST':
        p=generate_password_hash(request.form['password'])
        db.session.add(User(username=request.form['username'],password=p))
        db.session.commit();return redirect('/')
    return render_template('signup.html')

@main.route('/dashboard',methods=['GET','POST'])
@login_required
def dashboard():
    if request.method=='POST':
        f=request.files['resume']
        jd=request.form.get("jd","")
        os.makedirs("uploads",exist_ok=True)
        path=os.path.join("uploads",secure_filename(f.filename))
        f.save(path)
        r=analyze_resume(extract_text(path),jd)
        return render_template('dashboard.html',r=r)
    return render_template('dashboard.html',r=None)

@main.route('/logout')
@login_required
def logout():
    logout_user();return redirect('/')
