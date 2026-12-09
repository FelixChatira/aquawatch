from app import app
from flask import render_template, request, flash, redirect, url_for
@app.route("/")
def home():
	return render_template(
	"index.html",
	heading="Welcome to AquaWatch",
	unresolved_reports=3,
	reports = [
		{"location": "Zone A", "status": "REPORTED"},
		{"location": "Zone B", "status": "IN PROGRESS"},
		{"location": "Zone C", "status": "RESOLVED"}
	]
	)

@app.route("/reports", methods=["GET", "POST"])
def report():
	
	if request.method == "POST":
		location = request.form.get("location", "").strip()
		description = request.form.get("description", "").strip()

		if not location or not description:
			return "Location and description are required.", 400

		flash("Report submitted succefully!", "success")
		return redirect(url_for("home"))

	return "Reports page"
