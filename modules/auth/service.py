from sqlalchemy.orm import Session
from database.models import User
from modules.auth.utils import hash_password

# creating user
def create_user(db:Session, user_data):
    # check if user exists
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        return None

    # hash the plain password
    hashed_password = hash_password(
        user_data.password
    )

    # create new user
    new_user = User(
        fullName = user_data.fullName,
        email = user_data.email,
        hashed_password = hashed_password
    )

    # add it in db
    db.add(new_user)
    # save it permanently
    db.commit()
    # refresh the databse
    db.refresh(new_user)

    return new_user


# validating user(login)
def login_user(db: Session, user_data):
    # find user by emai
    # 
    pass