from flask import Flask, jsonify, request
from flask.views import MethodView
from sqlalchemy.exc import IntegrityError

from errors import HttpError
from db import Session, Adv

app = Flask(__name__)


@app.before_request
def before_request():
    session = Session()
    request.session = session


@app.after_request
def after_request(response):
    request.session.close()
    return response


@app.errorhandler(HttpError)
def error_handler(error: HttpError):
    response = jsonify({"error": error.message})
    response.status_code = error.code
    return response


def get_adv_by_id(adv_id: int) -> Adv:
    adv = request.session.get(Adv, adv_id)
    if adv is None:
        raise HttpError(404, "Adv not found")
    return adv

def add_adv(user: Adv):
    request.session.add(user)
    try:
        request.session.commit()
    except IntegrityError:
        response = jsonify({"error": "User already exists"})
        response.status_code = 409
        return response


class AdvView(MethodView):

    def get(self, adv_id: int):
        adv = get_adv_by_id(adv_id)
        return jsonify(adv.dict)

    def post(self):
        json_data = request.json
        adv = Adv(user=json_data["user"], title=json_data["title"], body=json_data["body"])
        add_adv(adv)
        return jsonify(adv.dict)

    def delete(self, adv_id: int):
        adv = get_adv_by_id(adv_id)
        request.session.delete(adv)
        request.session.commit()
        return jsonify({"status": "deleted"})

    def patch(self, adv_id: int):
        json_data = request.json
        adv = get_adv_by_id(adv_id)
        if json_data["user"] == adv.user:
            if "heading" in json_data:
                adv.heading = json_data["heading"]
            if "body" in json_data:
                adv.body = json_data["body"]
            add_adv(adv)
        else:
            raise HttpError(
                401,
                "You do not have permission to perform this action"
            )
        return jsonify(adv.dict)


adv_view = AdvView.as_view("adv_view")

app.add_url_rule("/adv", view_func=adv_view, methods=["POST"])
app.add_url_rule("/adv/<int:adv_id>", view_func=adv_view, methods=["GET", "DELETE", "PATCH"])

if __name__ == "__main__":
    app.run(debug=True)