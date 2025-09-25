from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import Post
from forms import PostForm
from extensions import db

bp = Blueprint('admin', __name__)

@bp.route('/')
def dashboard():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('admin/dashboard.html', posts=posts)

@bp.route('/post/new', methods=['GET', 'POST'])
def new_post():
    form = PostForm()
    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            excerpt=form.excerpt.data,
            featured_image=form.featured_image.data,
            is_published=form.is_published.data
        )
        db.session.add(post)
        db.session.commit()
        flash('Пост успешно создан!', 'success')
        return redirect(url_for('admin.dashboard'))
    return render_template('admin/post_form.html', form=form, title='Новый пост')

@bp.route('/post/<int:post_id>/edit', methods=['GET', 'POST'])
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)
    form = PostForm(obj=post)
    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        post.excerpt = form.excerpt.data
        post.featured_image = form.featured_image.data
        post.is_published = form.is_published.data
        db.session.commit()
        flash('Пост успешно обновлен!', 'success')
        return redirect(url_for('admin.dashboard'))
    return render_template('admin/post_form.html', form=form, title='Редактировать пост', post=post)

@bp.route('/post/<int:post_id>/delete', methods=['POST'])
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash('Пост успешно удален!', 'success')
    return redirect(url_for('admin.dashboard'))
