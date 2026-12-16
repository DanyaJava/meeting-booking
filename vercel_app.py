"""Serverless adapter for the existing booking service."""
import os
from pathlib import Path

from flask import Flask, jsonify, request

import app as legacy_adapter

legacy_adapter.FILE = os.environ.get("BOOKINGS_FILE", "/tmp/meeting-bookings.json")
app = Flask(__name__)


@app.get("/")
def index():
    return (Path(__file__).parent / "index.html").read_text(encoding="utf-8")


@app.get("/api/bookings")
def bookings():
    return jsonify(legacy_adapter.load())


@app.post("/api/bookings")
def create():
    try:
        return jsonify(legacy_adapter.create(request.get_json(force=True))), 201
    except (ValueError, TypeError, KeyError, AttributeError) as exc:
        return jsonify(error=str(exc)), 400


@app.post("/api/cancel")
def cancel():
    try:
        return jsonify(legacy_adapter.cancel(request.get_json(force=True).get("id")))
    except (ValueError, TypeError, KeyError, AttributeError) as exc:
        return jsonify(error=str(exc)), 400
