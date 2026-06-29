from flask import Flask, jsonify
import mysql.connector
import socket

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "status": "running",
        "service": "backend",
        "pod": socket.gethostname()
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


@app.route("/station")
def station():

    try:

        conn = mysql.connector.connect(
            host="mysql-service",
            user="root",
            password="root123",
            database="bpcl"
        )

        cursor = conn.cursor()

        cursor.execute("""
            SELECT petrol, diesel, revenue
            FROM fuel_data
            LIMIT 1
        """)

        row = cursor.fetchone()

        cursor.close()
        conn.close()

        return jsonify({

            "application": "BPCL Backend",

            "pod": socket.gethostname(),

            "petrol": row[0],

            "diesel": row[1],

            "revenue": row[2],

            "database": "Connected"

        })

    except Exception as e:

        return jsonify({

            "application": "BPCL Backend",

            "database": "Failed",

            "error": str(e)

        }), 500


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )