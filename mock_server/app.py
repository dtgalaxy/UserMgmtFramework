from flask import Flask, request, jsonify
from werkzeug.exceptions import NotFound
app = Flask(__name__)

# simple in-memory store
DB = {}
NEXT_ID = 1

def make_response(code, data, msg):
    return jsonify({'code': code, 'data': data, 'msg': msg})

@app.route('/api/v1/users', methods=['POST'])
def create_user():
    global NEXT_ID
    payload = request.get_json() or {}
    username = payload.get('username')
    email = payload.get('email')
    password = payload.get('password')
    if not username or not email or not password:
        return make_response(400, None, 'missing required fields'), 400
    # naive email validation
    if '@' not in email:
        return make_response(400, None, 'invalid email format'), 400
    for u in DB.values():
        if u['username'] == username or u['email'] == email:
            return make_response(409, None, 'user already exists'), 409
    user = {'id': NEXT_ID, 'username': username, 'email': email}
    DB[NEXT_ID] = user
    NEXT_ID += 1
    return make_response(200, {'id': user['id'], 'username': user['username']}, 'success'), 200

@app.route('/api/v1/users/<user_id>', methods=['GET'])
def get_user(user_id):
    try:
        user_id = int(user_id)
    except ValueError:
        return make_response(404, None, 'invalid user id'), 404

    user = DB.get(user_id)
    if not user:
        return make_response(404, None, 'user not found'), 404
    return make_response(200, {'id': user['id'], 'username': user['username'], 'email': user['email']}, 'success'), 200

@app.route('/api/v1/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = DB.get(user_id)
    if not user:
        return make_response(404, None, 'user not found'), 404
    payload = request.get_json() or {}
    email = payload.get('email')
    if email is None:
        return make_response(400, None, 'missing email'), 400
    if '@' not in email:
        return make_response(400, None, 'invalid email'), 400
    user['email'] = email
    DB[user_id] = user
    return make_response(200, None, 'success'), 200

@app.route('/api/v1/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in DB:
        return make_response(404, None, 'user not found'), 404
    DB.pop(user_id)
    return make_response(200, None, 'success'), 200

@app.route('/api/v1/users', methods=['GET'])
def list_users():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    keyword = request.args.get('keyword', '')
    items = [u for u in DB.values() if keyword.lower() in u['username'].lower()]
    total = len(items)
    start = (page-1)*size
    end = start + size
    paged = items[start:end]
    return make_response(200, {'total': total, 'list': paged}, 'success'), 200

if __name__ == '__main__':
    app.run(debug=True)
