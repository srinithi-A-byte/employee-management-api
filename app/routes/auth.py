# ==========================================================
# File: app/routes/auth.py
# Purpose:
# Authentication APIs
# ==========================================================


from flask import (
    Blueprint,
    request,
    jsonify
)


from flask_jwt_extended import (
    create_access_token
)


from app.database.session import SessionLocal


from app.models.user import User


from app.utils.security import (
    hash_password,
    verify_password
)





auth_bp = Blueprint(
    "auth",
    __name__
)





# ==========================================================
# Register User
#
# POST /register
# ==========================================================


@auth_bp.route(
    "/register",
    methods=["POST"]
)
def register():


    data=request.get_json()


    db=SessionLocal()


    user=User(

        username=data["username"],

        password=hash_password(
            data["password"]
        )

    )


    db.add(user)

    db.commit()


    db.close()



    return jsonify(

        {
            "message":
            "User registered"
        }

    ),201






# ==========================================================
# Login User
#
# POST /login
# ==========================================================


@auth_bp.route(
    "/login",
    methods=["POST"]
)
def login():


    data=request.get_json()


    db=SessionLocal()



    user=(

        db.query(User)

        .filter(
            User.username ==
            data["username"]
        )

        .first()

    )



    db.close()



    if not user:


        return jsonify(

            {
                "message":
                "Invalid username"
            }

        ),401





    if not verify_password(

        user.password,

        data["password"]

    ):


        return jsonify(

            {
                "message":
                "Invalid password"
            }

        ),401





    token=create_access_token(

        identity=str(user.id)

    )



    return jsonify(

        {
            "access_token":
            token
        }

    )