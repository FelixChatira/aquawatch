from app import app
from flask import render_template, request, flash, redirect, url_for
from app.database import get_all_reports
from app.database import get_all_reports, get_db_connection, get_report_count
@app.route("/")
def home():
	reports = get_all_reports()

	return render_template(
	"index.html",
	heading="Welcome to AquaWatch - Production CI/CD",
	unresolved_reports=get_report_count(),
	reports=reports
	)

@app.route("/reports", methods=["GET", "POST"])
def report():

    if request.method == "POST":
        location = request.form.get("location", "").strip()
        description = request.form.get("description", "").strip()

        if not location or not description:
            return "Location and description are required.", 400

        conn = get_db_connection()

        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO reports (location, description)
                    VALUES (%s, %s);
                    """,
                    (location, description)
                )
            conn.commit()
        finally:
            conn.close()

        flash("Report submitted successfully!", "success")
        return redirect(url_for("home"))

    return "Reports page"
