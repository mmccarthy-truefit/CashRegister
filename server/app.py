import os
from flask import Flask, jsonify, request, send_from_directory
from change_calculator import LOCALES, process_line

CLIENT_DIR = os.path.join(os.path.dirname(__file__), '..', 'client')

app = Flask(__name__, static_folder=CLIENT_DIR)


@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/api/process', methods=['POST'])
def process():
    data = request.get_json(force=True)

    content = data.get('content', '')
    locale  = data.get('locale', 'en-US')
    divisor = int(data.get('divisor', 3))
    mode    = data.get('mode', 'simple')

    if locale not in LOCALES:
        return jsonify({'error': f'Unsupported locale: {locale}'}), 400

    denoms  = LOCALES[locale]
    lines   = [l for l in content.splitlines() if l.strip()]
    results = [process_line(line, denoms, divisor, mode) for line in lines]
    output  = '\n'.join(results)

    return jsonify({
        'results': results,
        'output':  output,
        'format':  'Text (Simple)' if mode == 'simple' else 'Text (Verbose)',
        'length':  len(output),
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
