from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models.report import Report

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard")
@login_required
def dashboard():
    # res = Report.getOrderCount()
    # print(res)
    page_details = {
        "active": "dashboard",
        "username": current_user.username,
    }
    return render_template("dashboard/dashboard.html", page_details=page_details)

@dashboard_bp.route("/")
@login_required
def index():
    return redirect(url_for("dashboard.dashboard"))