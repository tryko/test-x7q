from flask import Flask, render_template, jsonify, request
import json, os

x7 = Flask(__name__)

def g3(p):
    with open(p, 'r') as f:
        return json.load(f)

def s9(p, d):
    with open(p, 'w') as f:
        json.dump(d, f)

@x7.route('/')
def m1():
    return render_template('p1.html')

@x7.route('/api/v', methods=['GET'])
def h4():
    d = g3('d7.json')
    return jsonify(d)

@x7.route('/api/v', methods=['POST'])
def k2():
    n = request.json
    d = g3('d7.json')
    d['items'].append(n)
    s9('d7.json', d)
    return jsonify({'ok': True})

@x7.route('/api/v/<int:i>', methods=['DELETE'])
def r8(i):
    d = g3('d7.json')
    d['items'] = [x for x in d['items'] if x.get('id') != i]
    s9('d7.json', d)
    return jsonify({'ok': True})

if __name__ == '__main__':
    if not os.path.exists('d7.json'):
        s9('d7.json', {'items': []})
    x7.run(debug=True, port=5000)
