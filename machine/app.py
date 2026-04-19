#!/usr/bin/env python3
"""
IAF Mission Briefing Service — CTF Challenge 2
Vulnerability: Python Pickle Deserialization + Custom Sandbox Escape
"""

import pickle
import base64
import io
import builtins
import types
import os
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# ──────────────────────────────────────────────
# Custom Restricted Unpickler
# ──────────────────────────────────────────────

BLOCKED_MODULES = {
    'os', 'subprocess', 'sys', 'socket',
    'importlib', 'shutil', 'pty', 'commands',
    'popen2', 'code', 'codeop', 'compiler',
}

BLOCKED_NAMES = {
    'system', 'popen', 'exec', 'eval',
    'execfile', 'compile', '__import__',
}

class RestrictedUnpickler(pickle.Unpickler):
    def find_class(self, module, name):

        if module in BLOCKED_MODULES:
            raise pickle.UnpicklingError(f"Module '{module}' is not permitted.")

        if name in BLOCKED_NAMES:
            raise pickle.UnpicklingError(f"Name '{name}' is not permitted.")

        if module == 'builtins':
            return getattr(builtins, name)

        if module == 'types':
            return getattr(types, name)

        if module == 'marshal':
            import marshal
            return getattr(marshal, name)

        if module == 'codecs':
            import codecs
            return getattr(codecs, name)

        raise pickle.UnpicklingError(f"Module '{module}' is not allowed.")


def safe_loads(data: bytes):
    return RestrictedUnpickler(io.BytesIO(data)).load()


# ──────────────────────────────────────────────
# Routes
# ──────────────────────────────────────────────

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():
    try:
        raw = request.get_json()
        if not raw or 'payload' not in raw:
            return jsonify({"error": "Missing 'payload' field."}), 400

        b64 = raw['payload']
        pickle_bytes = base64.b64decode(b64)

        import io as _io
        import sys as _sys

        old_stdout = _sys.stdout
        _sys.stdout = captured = _io.StringIO()

        try:
            safe_loads(pickle_bytes)
        finally:
            _sys.stdout = old_stdout

        output = captured.getvalue()

        # 🔥 FIXED BLOCK
        if 'ACCESS_GRANTED' in output:
            try:
                BASE_DIR = os.path.dirname(os.path.abspath(__file__))
                FLAG_PATH = os.path.join(BASE_DIR, "flag.txt")

                with open(FLAG_PATH, 'r') as f:
                    flag = f.read().strip()

                return jsonify({
                    "status": "ACCESS GRANTED",
                    "message": "Clearance verified. Accessing mission brief.",
                    "flag": flag
                })
            except Exception as e:
                return jsonify({"error": f"Flag file not accessible: {str(e)}"}), 500

        else:
            return jsonify({
                "status": "ACCESS DENIED",
                "message": "Payload executed but clearance string not found.",
                "output": output[:256]
            }), 403

    except pickle.UnpicklingError as e:
        return jsonify({"error": f"Unpickling error: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500


@app.route('/debug', methods=['GET'])
def debug():
    import inspect
    source = inspect.getsource(RestrictedUnpickler)
    return jsonify({
        "blocked_modules": list(BLOCKED_MODULES),
        "blocked_names": list(BLOCKED_NAMES),
        "unpickler_source": source
    })


@app.route('/hint', methods=['GET'])
def hint():
    level = request.args.get('level', '1')
    hints = {
        '1': "The sandbox blocks os and subprocess, but look at what modules ARE allowed.",
        '2': "builtins.__dict__ is a dictionary. Dictionaries have a __getitem__ method.",
        '3': "types.FunctionType + marshal.loads can reconstruct executable code."
    }
    return jsonify({"hint": hints.get(level, "No hint at this level.")})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8001)  
