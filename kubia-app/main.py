from flask import Flask, jsonify, request
import socket
import requests

app = Flask(__name__)
#request_count = 0 

@app.route('/', methods=['GET'])
def get_server_ip():
#    global request_count
#    request_count += 1
    # Получаем локальный IP сервера
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    return f"IP-адрес сервера: {local_ip}"
#    if request_count <= 5:
#        return f"IP-адрес сервера: {local_ip}"
#    else:
#        return "Pod die", 500

@app.route('/external')
def get_external_ip():
    try:
        response = requests.get('https://api.ipify.org?format=json', timeout=5)
        return jsonify({"external_ip": response.json()["ip"]})
    except:
        return "Не удалось получить внешний IP", 500

@app.route('/public', methods=['GET'])
def get_public_ip():
    # IP клиента, который отправил запрос
    client_ip = request.remote_addr
    return f"IP-адрес клиента: {client_ip}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

