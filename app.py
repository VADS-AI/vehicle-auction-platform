import csv
from io import StringIO

from flask import Flask, Response, redirect, render_template, request, url_for

from frontend.sample_data import VEHICLES

app = Flask(__name__, template_folder='frontend/templates', static_folder='frontend/static', static_url_path='/static')

@app.template_filter()
def money(value):
    return f'${value:,.0f}' if value >= 0 else f'-${-value:,.0f}'

@app.get('/')
def home():
    return render_template('vads_landing.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    # Local prototype only: no authentication or credential storage.
    if request.method == 'POST':
        return redirect(url_for('portal'))
    return render_template('login.html')

@app.post('/')
def login_from_root():
    return redirect(url_for('portal'))

@app.get('/portal')
def portal():
    # Retain the existing application portal template.
    from jinja2 import TemplateNotFound
    for template in ('portal.html', 'application_portal.html', 'home.html', 'index.html'):
        try:
            app.jinja_env.get_template(template)
        except TemplateNotFound as exc:
            if exc.name != template:
                raise
            continue
        return render_template(template)
    raise TemplateNotFound('portal.html')

@app.get('/shortlist')
def shortlist():
    auction = request.args.get('auction', '')
    model = request.args.get('model', '')
    mileage = request.args.get('mileage', type=int)
    vehicles = [
        vehicle for vehicle in VEHICLES
        if (not auction or vehicle.auction == auction)
        and (not model or vehicle.model == model)
        and (mileage is None or vehicle.mileage <= mileage)
    ]
    if request.args.get('export') == 'csv':
        output = StringIO()
        writer = csv.writer(output)
        writer.writerow(['Vehicle', 'Auction', 'Mileage', 'Current bid',
                         'Estimated resale', 'Max bid', 'Estimated profit at current bid', 'Decision'])
        for vehicle in vehicles:
            writer.writerow([vehicle.name, vehicle.auction, vehicle.mileage,
                             vehicle.bid, vehicle.resale, vehicle.max_bid,
                             vehicle.profit, vehicle.decision])
        return Response(output.getvalue(), mimetype='text/csv', headers={
            'Content-Disposition': 'attachment; filename="weekly-shortlist.csv"'
        })
    selected = next((v for v in vehicles if v.id == request.args.get('vehicle')),
                    vehicles[0] if vehicles else None)
    return render_template(
        'shortlist.html', vehicles=vehicles, selected=selected,
        auctions=sorted({v.auction for v in VEHICLES}),
        models=sorted({v.model for v in VEHICLES}),
        auction=auction, model=model, mileage=mileage,
        mileage_options=(50000, 60000, 75000, 100000),
    )

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
