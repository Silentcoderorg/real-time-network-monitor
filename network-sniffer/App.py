from flask import Flask, jsonify, render_template
from packet_sniffer import get_packets
import threading
from packet_sniffer import start_sniffing

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/packets")
def packets():
    data = get_packets()
    return jsonify(data)


if __name__ == "__main__":
    thread = threading.Thread(target=start_sniffing)
    thread.daemon = True
    thread.start()

    app.run(debug=True)
