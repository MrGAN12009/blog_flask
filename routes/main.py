from flask import Blueprint, render_template
from models import Post

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    posts = Post.query.filter_by(is_published=True).order_by(Post.created_at.desc()).limit(6).all()
    return render_template('index.html', posts=posts)
