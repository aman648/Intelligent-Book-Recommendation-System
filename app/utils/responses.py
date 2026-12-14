from flask import jsonify
def success(data=None, message="ok", status=200, meta=None):
    payload = {"success": True, "message": message, "data": data}
    if meta is not None: payload["meta"] = meta
    return jsonify(payload), status
def failure(message, status=400, code="validation_error", details=None):
    error = {"code": code, "message": message}
    if details is not None: error["details"] = details
    return jsonify({"success": False, "error": error}), status
