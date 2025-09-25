from flask import Flask
from config import Config
from extensions import db
from models import Post
from routes import main, admin, blog
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    
    # Register blueprints
    app.register_blueprint(main.bp)
    app.register_blueprint(admin.bp, url_prefix='/admin')
    app.register_blueprint(blog.bp, url_prefix='/blog')
    
    # Create tables and sample data
    with app.app_context():
        db.create_all()
        if Post.query.count() == 0:
            create_sample_posts()
    
    return app

def create_sample_posts():
    """Create sample blog posts"""
    sample_posts = [
        {
            'title': 'Добро пожаловать в мой блог!',
            'content': 'Это мой первый пост в блоге. Здесь я буду делиться своими мыслями, опытом и интересными находками. Надеюсь, вам понравится читать мои статьи!',
            'excerpt': 'Первый пост в блоге с приветствием и планами на будущее.',
            'featured_image': 'https://images.unsplash.com/photo-1499750310107-5fef28a66643?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'
        },
        {
            'title': 'Изучение Flask: с чего начать',
            'content': 'Flask - это легковесный веб-фреймворк для Python. В этой статье я расскажу о том, как начать изучение Flask, какие ресурсы использовать и как создать свой первый веб-сайт.',
            'excerpt': 'Руководство для начинающих по изучению Flask.',
            'featured_image': 'https://images.unsplash.com/photo-1555066931-4365d14bab8c?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'
        },
        {
            'title': 'Современный веб-дизайн: тренды 2024',
            'content': 'Веб-дизайн постоянно развивается. В этой статье рассмотрим основные тренды 2024 года: минимализм, темные темы, анимации и многое другое.',
            'excerpt': 'Обзор актуальных трендов в веб-дизайне на 2024 год.',
            'featured_image': 'https://images.unsplash.com/photo-1460925895917-afdab827c52f?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'
        },
        {
            'title': 'Python для веб-разработки',
            'content': 'Python - отличный выбор для веб-разработки. Рассмотрим основные фреймворки: Django, Flask, FastAPI и их преимущества.',
            'excerpt': 'Обзор Python фреймворков для веб-разработки.',
            'featured_image': 'https://images.unsplash.com/photo-1526379095098-d400fd0bf935?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'
        },
        {
            'title': 'Создание адаптивного дизайна',
            'content': 'Адаптивный дизайн - это основа современного веб-разработки. Узнайте, как создавать сайты, которые отлично выглядят на всех устройствах.',
            'excerpt': 'Руководство по созданию адаптивного дизайна.',
            'featured_image': 'https://images.unsplash.com/photo-1551650975-87deedd944c3?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'
        }
    ]
    
    for post_data in sample_posts:
        post = Post(
            title=post_data['title'],
            content=post_data['content'],
            excerpt=post_data['excerpt'],
            featured_image=post_data['featured_image']
        )
        db.session.add(post)
    
    db.session.commit()

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
