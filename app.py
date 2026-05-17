from flask import Flask, request, jsonify, Response, render_template
import requests
import os

# 𝐃𝐄𝐕𝐄𝐋𝐎𝐏𝐄𝐑 - @𝗩𝗭𝗥𝟳𝗫
# 𝐓𝐄𝐋𝐄𝐆𝐑𝐀𝐌 - @𝗫𝗲𝗻𝗼𝗻𝗦𝘆𝗻𝘁𝗮𝘅

authkey_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ProxyTether', 'ips.py')

if not os.path.exists(authkey_path):
    print("Unsuccessful")
    exit(1)

try:
    from ProxyTether.ips import ip
except ImportError:
    print("Unsuccessful")
    exit(1)

app = Flask(__name__, template_folder="MainApplication", static_folder="ApplicationStatic")

SUPPORTED_COUNTRIES = {
    'pl': 'Poland - Fast Speed',
    'us': 'United States - Normal Speed',
    'sg': 'Singapore - Normal Speed',
    'de': 'Germany - Slow Speed'
}

@app.route('/', methods=['GET', 'POST'])
def home():
    Title = "SecureProxy - Access Content Securely"
    
    if request.method == 'GET':
        return render_template("index.html", Title=Title)
    
    if request.is_json:
        data_input = request.get_json()
    else:
        data_input = request.form

    url = data_input.get('url')
    country = data_input.get('country', 'pl').lower()
    user_ip = request.remote_addr

    if not url or country not in SUPPORTED_COUNTRIES:
        return jsonify({"error": "Unauthorized Action."}), 400

    proxy_url = 'https://cdn.proxyium.com/proxyrequest.php'
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
        'User-Agent': 'Mozilla/5.0 (Linux; Android 12; SM-F926B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36',
        'Origin': 'https://proxyium.com',
        'Referer': 'https://proxyium.com/',
        'X-Forwarded-For': user_ip
    }
    data = {
        'type': '',
        'proxy_country': country,
        'url': url
    }

    try:
        res = requests.post(proxy_url, headers=headers, data=data)
        return Response(res.content, status=res.status_code, content_type=res.headers.get('Content-Type'))
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/privacy-policy') 
def privacy_policy():
    Title = "SecureProxy - Privacy Policies"
    return render_template("PrivacyPolicy.html", Title=Title)
    
@app.route('/about') 
def about():
    Title = "SecureProxy - About us"
    return render_template("About-Us.html", Title=Title)
    
@app.route('/servers') 
def servers():
    Title = "SecureProxy - Server information"
    Status = "Online"
    return render_template("Server-info.html", Title=Title, Status=Status)

@app.route('/CountryList')
def country_list():
    return jsonify({
        "Supported_Countries": SUPPORTED_COUNTRIES,
        "Developer": "@XenonSyntax"
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)