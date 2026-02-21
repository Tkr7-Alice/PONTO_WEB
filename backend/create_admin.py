from app import create_app
from app.extensions import db
from app.models.admin import Admin

app = create_app()

with app.app_context():
    if not Admin.query.filter_by(email="admin@tkr7.com").first():
        admin = Admin(email="admin@tkr7.com")
        admin.set_password("123456")
        db.session.add(admin)
        db.session.commit()
        print("Admin criado com sucesso 🚀")
    else:
        print("Admin já existe")