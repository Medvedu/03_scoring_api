import datetime
import hashlib
import json
import logging
import uuid
from argparse import ArgumentParser
from http.server import BaseHTTPRequestHandler, HTTPServer

from constants import *
from scoring import get_interests, get_score
from src.requests.client_interests import ClientsInterestsRequest
from src.requests.method import MethodRequest
from src.requests.online_score import OnlineScoreRequest


def check_auth(request):
    if request.is_admin:
        digest = hashlib.sha512(
            (datetime.datetime.now().strftime("%Y%m%d%H") + ADMIN_SALT).encode("utf-8")
        ).hexdigest()

        return digest == request.token

    digest = hashlib.sha512(
        (request.account + request.login + SALT).encode("utf-8")
    ).hexdigest()

    return digest == request.token


def method_handler(request, ctx, store):
    body = request["body"]
    try:
        mreq = MethodRequest(body)
    except ValueError as e:
        return str(e), INVALID_REQUEST

    if not check_auth(mreq):
        return "Forbidden", FORBIDDEN

    method = mreq.method
    args = mreq.arguments or {}

    if method == "online_score":
        return handle_online_score_request(args=args, ctx=ctx, mreq=mreq, store=store)

    elif method == "clients_interests":
        return handle_clients_interests(args=args, ctx=ctx, store=store)

    return "Invalid method", INVALID_REQUEST


def handle_online_score_request(args, ctx, mreq, store):
    try:
        sreq = OnlineScoreRequest(args)
    except ValueError as e:
        return str(e), INVALID_REQUEST

    ctx["has"] = [f for f in OnlineScoreRequest._fields if getattr(sreq, f) is not None]

    if mreq.is_admin:
        admin_score = 42
        return {"score": admin_score}, OK

    score = get_score(
        store,
        phone=sreq.phone,
        email=sreq.email,
        birthday=sreq.birthday,
        gender=sreq.gender,
        first_name=sreq.first_name,
        last_name=sreq.last_name,
    )

    return {"score": score}, OK


def handle_clients_interests(args, ctx, store):
    try:
        ireq = ClientsInterestsRequest(args)
    except ValueError as e:
        return str(e), INVALID_REQUEST

    ctx["nclients"] = len(ireq.client_ids)

    response = {cid: get_interests(store, cid) for cid in ireq.client_ids}
    return response, OK


class MainHTTPHandler(BaseHTTPRequestHandler):
    router = {"method": method_handler}
    store = None

    def get_request_id(self, headers):
        return headers.get("HTTP_X_REQUEST_ID", uuid.uuid4().hex)

    def do_POST(self):
        response, code = {}, OK
        context = {"request_id": self.get_request_id(self.headers)}
        request = None
        try:
            data_string = self.rfile.read(int(self.headers["Content-Length"]))
            request = json.loads(data_string.decode("utf-8"))
        except Exception:
            code = BAD_REQUEST

        if request:
            path = self.path.strip("/")
            logging.info("%s: %s %s" % (self.path, data_string, context["request_id"]))
            if path in self.router:
                try:
                    response, code = self.router[path](
                        request={"body": request, "headers": self.headers},
                        ctx=context,
                        store=self.store,
                    )
                except Exception as e:
                    logging.exception("Unexpected error: %s" % e)
                    code = INTERNAL_ERROR
            else:
                code = NOT_FOUND

        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        if code not in ERRORS:
            r = {"response": response, "code": code}
        else:
            r = {"error": response or ERRORS.get(code, "Unknown Error"), "code": code}
        context.update(r)
        logging.info(context)
        self.wfile.write(json.dumps(r).encode("utf-8"))
        return


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("-p", "--port", action="store", type=int, default=8080)
    parser.add_argument("-l", "--log", action="store", default=None)
    args = parser.parse_args()
    logging.basicConfig(
        filename=args.log,
        level=logging.INFO,
        format="[%(asctime)s] %(levelname).1s %(message)s",
        datefmt="%Y.%m.%d %H:%M:%S",
    )
    server = HTTPServer(("localhost", args.port), MainHTTPHandler)
    logging.info("Starting server at %s" % args.port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    server.server_close()
