import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from flask import Flask, render_template, request, redirect, url_for, flash
import click
import zipfile
import os
from flask_sqlalchemy import SQLAlchemy
from flask.cli import with_appcontext
from flask_login import LoginManager, current_user, login_required

app = Flask(__name__)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
app.config.from_pyfile('config.py')
db = SQLAlchemy(app)

from .models import *

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/problems')
def problems():
    return render_template('problems.html')

from .judge_services import JudgeService

@app.route('/submit', methods=['GET', 'POST'])
@login_required
def submit():
    if request.method == 'POST':
        platform = request.form.get('platform')
        problem_id = request.form.get('problem_id')
        code = request.form.get('code')
        language = request.form.get('language')
        
        if not all([platform, problem_id, code, language]):
            flash('请填写所有必填字段', 'danger')
            return redirect(url_for('submit'))
        
        try:
            service = JudgeService()
            result = service.submit(platform, problem_id, code, language)
            
            # 保存提交记录
            submission = Submission(
                code=code,
                language=language,
                result='Submitted',
                user_id=current_user.id,
                problem_id=problem_id
            )
            db.session.add(submission)
            db.session.commit()
            
            flash(f"代码已提交到{result['platform']}", 'success')
            return redirect(url_for('problems'))
        except Exception as e:
            flash(str(e), 'danger')
    
    return render_template('submit.html')

from flask_login import LoginManager, current_user, login_required

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

from werkzeug.security import generate_password_hash, check_password_hash

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('登录成功', 'success')
            return redirect(url_for('index'))
        flash('用户名或密码错误', 'danger')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        email = request.form.get('email')
        
        if User.query.filter_by(username=username).first():
            flash('用户名已存在', 'danger')
            return redirect(url_for('register'))
            
        if User.query.filter_by(email=email).first():
            flash('邮箱已被注册', 'danger')
            return redirect(url_for('register'))
            
        user = User(
            username=username,
            password_hash=generate_password_hash(password),
            email=email
        )
        db.session.add(user)
        db.session.commit()
        
        flash('注册成功，请登录', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/submissions')
@login_required
def submissions():
    submissions = current_user.submissions.order_by(Submission.created_at.desc()).all()
    return render_template('submissions.html', submissions=submissions)

@app.route('/submission/<int:submission_id>')
@login_required
def submission_detail(submission_id):
    submission = Submission.query.get_or_404(submission_id)
    if submission.user_id != current_user.id:
        flash('无权查看此提交', 'danger')
        return redirect(url_for('submissions'))
    return render_template('submission_detail.html', submission=submission)

@app.route('/bind', methods=['GET', 'POST'])
@login_required
def bind_accounts():
    if request.method == 'POST':
        current_user.codeforces_handle = request.form.get('codeforces')
        current_user.spoj_handle = request.form.get('spoj')
        current_user.uva_handle = request.form.get('uva')
        current_user.atcoder_handle = request.form.get('atcoder')
        db.session.commit()
        flash('账号绑定已更新', 'success')
        return redirect(url_for('bind_accounts'))
    return render_template('bind_accounts.html')

@app.route('/admin/import', methods=['GET', 'POST'])
@login_required
def import_problems():
    if not current_user.is_admin:  # 需要先添加is_admin字段到User模型
        flash('无权访问', 'danger')
        return redirect(url_for('index'))
        
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('未选择文件', 'danger')
            return redirect(request.url)
            
        file = request.files['file']
        if file.filename == '':
            flash('未选择文件', 'danger')
            return redirect(request.url)
            
        if file and file.filename.endswith('.zip'):
            try:
                # 保存上传的zip文件
                zip_path = os.path.join('problem', file.filename)
                file.save(zip_path)
                
                # 调用命令行导入
                os.system(f'flask import-problems')
                
                flash('题目导入成功', 'success')
                return redirect(url_for('problems'))
            except Exception as e:
                flash(f'导入失败: {str(e)}', 'danger')
    
    return render_template('import.html')

@click.command('init-db')
@with_appcontext
def init_db_command():
    """初始化数据库"""
    db.create_all()
    click.echo('数据库已初始化')

@click.command('add-sample')
@with_appcontext
def add_sample_command():
    """添加示例数据"""
    # 添加管理员用户
    admin = User(
        username='admin',
        password_hash=generate_password_hash('admin123'),
        email='admin@example.com',
        is_admin=True
    )
    db.session.add(admin)
    
    # 添加示例题目
    problem = Problem(
        title='A+B问题',
        description='计算两个整数的和',
        time_limit=1,
        memory_limit=256
    )
    db.session.add(problem)
    db.session.commit()
    click.echo('示例数据已添加')

import yaml
import markdown
from bs4 import BeautifulSoup

@click.command('import-problems')
@with_appcontext
def import_problems_command():
    """从压缩文件导入题目"""
    try:
        # 解压文件
        with zipfile.ZipFile('problem/Export.zip', 'r') as zip_ref:
            zip_ref.extractall('problem/exported')
        
        # 遍历解压后的目录
        base_dir = 'problem/exported'
        for problem_dir in os.listdir(base_dir):
            if not problem_dir.isdigit():
                continue
                
            problem_path = os.path.join(base_dir, problem_dir)
            yaml_path = os.path.join(problem_path, 'problem.yaml')
            md_path = os.path.join(problem_path, 'problem.md')
            
            # 解析YAML文件
            with open(yaml_path, 'r', encoding='utf-8') as f:
                problem_data = yaml.safe_load(f)
                
            # 解析Markdown描述
            with open(md_path, 'r', encoding='utf-8') as f:
                html = markdown.markdown(f.read())
                soup = BeautifulSoup(html, 'html.parser')
                description = soup.get_text()
                
            # 创建或更新题目
            problem = Problem.query.filter_by(id=int(problem_dir)).first()
            if not problem:
                problem = Problem(id=int(problem_dir))
                db.session.add(problem)
                
            problem.title = problem_data.get('title', '未命名题目')
            problem.description = description
            problem.time_limit = problem_data.get('time_limit', 1)
            problem.memory_limit = problem_data.get('memory_limit', 256)
            
        db.session.commit()
        click.echo(f'成功导入 {len(os.listdir(base_dir))} 道题目')
    except Exception as e:
        db.session.rollback()
        click.echo(f'导入失败: {str(e)}')

app.cli.add_command(init_db_command)
app.cli.add_command(add_sample_command)

if __name__ == '__main__':
    app.run(debug=True)
