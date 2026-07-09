from flask import Flask, render_template, request, redirect

from modules.gui.services.dashboard import (
    get_dashboard,
    get_status
)

from modules.gui.services.pending import (
    get_next_pending,
    perform_action
)

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)


@app.route("/")
def dashboard():

    selected_city = request.args.get("city")

    dashboard_data = get_dashboard(selected_city)

    cities = list(get_dashboard().keys())

    status = get_status()

    return render_template(
        "dashboard.html",
        dashboard_data=dashboard_data,
        cities=cities,
        selected_city=selected_city,
        status=status
    )


@app.route("/pending")
def pending():

    lead = get_next_pending()

    return render_template(
        "pending.html",
        lead=lead,
        status=get_status()
    )


@app.route("/pending/<action>/<int:lead_id>", methods=["POST"])
def pending_action(action, lead_id):

    perform_action(lead_id, action)

    return redirect("/pending")
