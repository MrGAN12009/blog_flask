from flask import Blueprint, render_template, request
from models import Post

bp = Blueprint('blog', __name__)

@bp.route('/')
def blog_index():
    page = request.args.get('page', 1, type=int)
    posts = Post.query.filter_by(is_published=True).order_by(Post.created_at.desc()).paginate(
        page=page, per_page=6, error_out=False
    )
    return render_template('blog/index.html', posts=posts)

@bp.route('/<int:post_id>')
def post_detail(post_id):
    post = Post.query.get_or_404(post_id)
    recent_posts = Post.query.filter_by(is_published=True).filter(Post.id != post_id).order_by(Post.created_at.desc()).limit(5).all()
    return render_template('blog/post_detail.html', post=post, recent_posts=recent_posts)
