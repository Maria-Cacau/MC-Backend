"""Rotas do cadastro — POST /orders, /orders/<pedido>/retry e /orders/<pedido>/replacements."""

from flask import Blueprint, jsonify, request

from .service import CreationService

creation_bp = Blueprint("creation", __name__)
_service = CreationService()


@creation_bp.post("/orders")
def post_order():
    number = _service.create(request.get_json(silent=True))
    return jsonify({"number": number}), 201


@creation_bp.post("/orders/<number>/retry")
def post_retry(number: str):
    return jsonify({"number": _service.retry(number)}), 201


@creation_bp.post("/orders/<number>/replacements")
def post_replacement(number: str):
    created = _service.create(request.get_json(silent=True), original=number)
    return jsonify({"number": created}), 201
