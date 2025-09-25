from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length

class PostForm(FlaskForm):
    title = StringField('Заголовок', validators=[DataRequired(), Length(min=1, max=200)])
    content = TextAreaField('Содержание', validators=[DataRequired()])
    excerpt = TextAreaField('Краткое описание', validators=[Length(max=500)])
    featured_image = StringField('URL изображения')
    is_published = BooleanField('Опубликовать')
    submit = SubmitField('Сохранить')
