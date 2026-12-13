from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_connection

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    with get_connection() as conn:
        if search:
            pattern = f"%{search}%"
            devices = conn.execute(
                "SELECT * FROM devices WHERE name LIKE ? OR ip_address LIKE ? OR device_type LIKE ? ORDER BY id DESC",
                (pattern, pattern, pattern)
            ).fetchall()
        else:
            devices = conn.execute("SELECT * FROM devices ORDER BY id DESC").fetchall()
    return render_template("index.html", devices=devices, search=search)

@app.route("/add", methods=["GET", "POST"])
def add_device():
    if request.method == "POST":
        values = [request.form.get(k, "").strip() for k in
                  ("name", "ip_address", "device_type", "location", "status")]
        name, ip_address, device_type, location, status = values
        if not name or not ip_address or not device_type:
            flash("Name, IP address, and device type are required.", "error")
            return render_template("add_device.html")
        with get_connection() as conn:
            conn.execute("INSERT INTO devices (name, ip_address, device_type, location, status) VALUES (?, ?, ?, ?, ?)",
                         (name, ip_address, device_type, location, status or "Active"))
        flash("Device added successfully.", "success")
        return redirect(url_for("index"))
    return render_template("add_device.html")

@app.route("/edit/<int:device_id>", methods=["GET", "POST"])
def edit_device(device_id):
    with get_connection() as conn:
        device = conn.execute("SELECT * FROM devices WHERE id=?", (device_id,)).fetchone()
        if device is None:
            flash("Device not found.", "error")
            return redirect(url_for("index"))
        if request.method == "POST":
            values = [request.form.get(k, "").strip() for k in
                      ("name", "ip_address", "device_type", "location", "status")]
            name, ip_address, device_type, location, status = values
            if not name or not ip_address or not device_type:
                flash("Name, IP address, and device type are required.", "error")
                return render_template("edit_device.html", device=device)
            conn.execute("UPDATE devices SET name=?, ip_address=?, device_type=?, location=?, status=? WHERE id=?",
                         (name, ip_address, device_type, location, status or "Active", device_id))
            flash("Device updated successfully.", "success")
            return redirect(url_for("index"))
    return render_template("edit_device.html", device=device)

@app.route("/delete/<int:device_id>", methods=["POST"])
def delete_device(device_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM devices WHERE id=?", (device_id,))
    flash("Device deleted.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
