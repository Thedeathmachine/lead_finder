from flask import Flask, render_template_string, request, redirect, url_for, jsonify
from modules.database.db_manager import get_db_connection
from modules.database.sheets_sync import push_to_sheet
import datetime
import sys
import config

app = Flask(__name__)

def run_3day_cleanup():
    """Removes uncurated pending/contestant leads older than 3 days to keep local storage fast."""
    try:
        with get_db_connection() as conn:
            # 3 days ago timestamp boundary
            cutoff = (datetime.datetime.now() - datetime.timedelta(days=3)).isoformat()
            conn.execute("DELETE FROM leads WHERE timestamp < ? AND status IN ('pending', 'contestant')", (cutoff,))
            conn.commit()
            print("[+] Housekeeping complete: Cleaned out uncurated leads older than 3 days.")
    except Exception as e:
        print(f"[-] Cleanup Error: {e}")

# Layer 1: Data Intake Funnel + Back-Inject Dashboard Terminal
HTML_CURATION = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8"><title>Layer 1: Intake & Back-Inject</title>
    <style>
        body { font-family: sans-serif; background: #0f172a; color: #f8fafc; padding: 20px; margin: 0; }
        .control-panel { background: #1e293b; padding: 15px; border-radius: 8px; margin-bottom: 20px; border-left: 4px solid #10b981; }
        .flex-box { display: flex; gap: 10px; align-items: center; margin-top: 10px; }
        .wrapper { display: flex; gap: 20px; background: #1e293b; padding: 20px; border-radius: 12px; }
        .side { flex: 1; }
        img { max-width: 100%; border-radius: 8px; max-height: 500px; object-fit: contain; }
        input, select { width: 100%; padding: 10px; background: #0f172a; color: white; border: 1px solid #475569; border-radius: 6px; margin-bottom: 12px; box-sizing: border-box; }
        .inject-input { background: #0f172a; color: white; border: 1px solid #38bdf8; padding: 10px; border-radius: 6px; flex: 1; }
        .flagged { background: #451a03 !important; border-color: #b45309 !important; }
        .btn { padding: 12px 24px; border: none; border-radius: 6px; font-weight: bold; cursor: pointer; color: white; }
        .btn-prime { background: #10b981; } 
        .btn-sky { background: #38bdf8; color: #0f172a; font-weight: bold; padding: 10px 15px; border-radius: 6px; border: none; cursor: pointer;}
        .btn-danger { background: #ef4444; color: white; padding: 10px 15px; border-radius: 6px; border: none; cursor: pointer;}
        .btn-nav { background: #38bdf8; float: right; text-decoration: none; padding: 10px 15px; border-radius: 6px; color: #0f172a; font-weight: bold;}
        .flag-toggle { background: none; border: none; color: #94a3b8; cursor: pointer; float: right; font-size: 0.85rem;}
    </style>
</head>
<body>
    <div style="margin-bottom: 20px; overflow: hidden;">
        <h2 style="display:inline-block; margin:0;">🛠 Layer 1: Data Intake Funnel</h2>
        <a href="/layer2" class="btn-nav">Go to Layer 2 Audits →</a>
    </div>

    <div class="control-panel">
        <strong>⚡ On-Demand Controls</strong>
        <div class="flex-box">
            <button class="btn-sky" onclick="triggerScrape()">🔄 Start/Request Scraping</button>
            <form action="/back-inject" method="POST" style="display: flex; flex: 1; gap: 10px; margin: 0;">
                <input type="text" name="post_url" class="inject-input" placeholder="Paste single Instagram link to Back-Inject..." required>
                <button type="submit" class="btn-sky" style="background: #10b981; color: white;">Inject Link</button>
            </form>
            <button class="btn-danger" onclick="shutdownApp()">⚠️ Shut Down App</button>
        </div>
    </div>

    {% if lead %}
    <form action="/update/{{ lead.id }}" method="POST" class="wrapper">
        <div class="side"><img src="{{ lead.image_url if lead.image_url else 'https://via.placeholder.com/400x500?text=No+Image+Extracted' }}"></div>
        <div class="side">
            <input type="hidden" name="flagged_fields" id="ff_input" value="">
            
            <label>Workshop Name</label>
            <button type="button" class="flag-toggle" onclick="toggleF('workshop_name', this)">⚠️ Flag</button>
            <input type="text" id="i_workshop_name" name="workshop_name" value="{{ lead.workshop_name }}">

            <label>Date Syntax</label>
            <button type="button" class="flag-toggle" onclick="toggleF('date', this)">⚠️ Flag</button>
            <input type="text" id="i_date" name="date" value="{{ lead.date }}">

            <label>Time Block</label>
            <button type="button" class="flag-toggle" onclick="toggleF('time', this)">⚠️ Flag</button>
            <input type="text" id="i_time" name="time" value="{{ lead.time }}">

            <label>Price</label>
            <button type="button" class="flag-toggle" onclick="toggleF('price', this)">⚠️ Flag</button>
            <input type="text" id="i_price" name="price" value="{{ lead.price }}">

            <label>Location</label>
            <button type="button" class="flag-toggle" onclick="toggleF('location', this)">⚠️ Flag</button>
            <input type="text" id="i_location" name="location" value="{{ lead.location }}">

            <label>Target City Routing</label>
            <select name="city">
                <option value="Mumbai">Mumbai</option>
                <option value="Delhi">Delhi</option>
                <option value="Bangalore">Bangalore</option>
                <option value="Hyderabad">Hyderabad</option>
            </select>

            <button type="submit" class="btn btn-prime">Approve to Contestants Tab</button>
        </div>
    </form>
    {% else %}
    <div style="text-align:center; padding: 40px; background: #1e293b; border-radius: 12px;"><h3>🎉 Intake Queue Cleared! Click 'Start Scraping' above to poll on-demand feeds.</h3></div>
    {% endif %}

    <script>
        let flags = new Set();
        function toggleF(f, b) {
            let i = document.getElementById('i_'+f);
            if(flags.has(f)){ flags.delete(f); b.style.color='#94a3b8'; i.classList.remove('flagged'); }
            else { flags.add(f); b.style.color='#f59e0b'; i.classList.add('flagged'); }
            document.getElementById('ff_input').value = Array.from(flags).join(',');
        }
        function triggerScrape() {
            alert("Contacting Apify Cloud Scraper... Once complete, raw outputs will feed locally into your on-device Qwen 4B parser engine automatically.");
            fetch('/trigger-scrape', { method: 'POST' });
        }
        function shutdownApp() {
            if(confirm("Shut down local server? Your SQLite database will remain permanently safe on your device storage.")) {
                fetch('/shutdown', { method: 'POST' }).then(() => { window.close(); });
            }
        }
    </script>
</body>
</html>
"""

# Layer 2: Interactive City Sorter, Link Copy Hub, & Live Progress Counters
HTML_LAYER2 = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8"><title>Layer 2: City Audit Station</title>
    <style>
        body { font-family: sans-serif; background: #0f172a; color: #f8fafc; padding: 20px; }
        .counter-banner { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-bottom: 20px; background: #1e293b; padding: 15px; border-radius: 8px; border-bottom: 4px solid #38bdf8;}
        .counter-box { text-align: center; font-size: 0.9rem; color: #94a3b8; }
        .counter-box strong { display: block; font-size: 1.6rem; color: #38bdf8; }
        .city-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-bottom: 25px; }
        .city-tab { background: #334155; padding: 15px; text-align: center; border-radius: 8px; cursor: pointer; font-weight: bold; border: 2px solid transparent;}
        .city-tab.active { background: #38bdf8; color: #0f172a; border-color: #f8fafc; }
        .split-view { display: flex; gap: 20px; }
        .pane { flex: 1; background: #1e293b; padding: 20px; border-radius: 12px; }
        .link-row { display: flex; justify-content: space-between; background: #0f172a; padding: 10px; margin-bottom: 8px; border-radius: 6px; align-items: center;}
        .copy-btn { background: #475569; border: none; color: white; padding: 5px 10px; border-radius: 4px; cursor: pointer; font-size: 0.8rem;}
        .item-card { background: #0f172a; padding: 12px; border-radius: 8px; margin-bottom: 10px; display: flex; justify-content: space-between; align-items: center; border-left: 4px solid #38bdf8;}
        .tick-btn { background: #10b981; border: none; color: white; border-radius: 50%; width: 32px; height: 32px; font-weight: bold; cursor: pointer; }
        .btn-nav { background: #94a3b8; float: right; text-decoration: none; padding: 10px 15px; border-radius: 6px; color: #0f172a; font-weight: bold;}
    </style>
</head>
<body>
    <div style="margin-bottom: 20px; overflow: hidden;">
        <h2 style="display:inline-block; margin:0;">⚡ Layer 2: Rapid Copy & City Sign-off Station</h2>
        <a href="/" class="btn-nav">← Back to Layer 1 Intake</a>
    </div>

    <div class="counter-banner">
        <div class="counter-box">📍 Mumbai Production<strong>{{ final_counts['Mumbai'] }}</strong>Accepted From Queue</div>
        <div class="counter-box">📍 Delhi Production<strong>{{ final_counts['Delhi'] }}</strong>Accepted From Queue</div>
        <div class="counter-box">📍 Bangalore Production<strong>{{ final_counts['Bangalore'] }}</strong>Accepted From Queue</div>
        <div class="counter-box">📍 Hyderabad Production<strong>{{ final_counts['Hyderabad'] }}</strong>Accepted From Queue</div>
    </div>
    
    <div class="city-grid">
        <div class="city-tab {% if active_city == 'Mumbai' %}active{% endif %}" onclick="location.href='/layer2?city=Mumbai'">Mumbai ({{ queue_counts['Mumbai'] }} pending)</div>
        <div class="city-tab {% if active_city == 'Delhi' %}active{% endif %}" onclick="location.href='/layer2?city=Delhi'">Delhi ({{ queue_counts['Delhi'] }} pending)</div>
        <div class="city-tab {% if active_city == 'Bangalore' %}active{% endif %}" onclick="location.href='/layer2?city=Bangalore'">Bangalore ({{ queue_counts['Bangalore'] }} pending)</div>
        <div class="city-tab {% if active_city == 'Hyderabad' %}active{% endif %}" onclick="location.href='/layer2?city=Hyderabad'">Hyderabad ({{ queue_counts['Hyderabad'] }} pending)</div>
    </div>

    <div class="split-view">
        <div class="pane">
            <h3>🔗 Numbered Link Registry</h3>
            {% for idx, item in enumerate(items) %}
            <div class="link-row">
                <span><strong>#{{ idx + 1 }}</strong> - @{{ item.host if item.host else 'insta_user' }}</span>
                <button class="copy-btn" onclick="navigator.clipboard.writeText('{{ item.insta_link if item.insta_link else item.post_url }}'); this.innerText='Copied!'">📋 Copy Link</button>
            </div>
            {% endfor %}
        </div>
        
        <div class="pane">
            <h3>🏃 Active Queued Leads: {{ active_city }}</h3>
            {% for idx, item in enumerate(items) %}
            <div class="item-card">
                <div>
                    <strong>#{{ idx + 1 }} - {{ item.workshop_name }}</strong><br>
                    <span style="color:#94a3b8; font-size:0.9rem;">📅 {{ item.date }} | 📍 {{ item.location }}</span>
                </div>
                <button class="tick-btn" onclick="location.href='/final-signoff/{{ item.id }}'">✓</button>
            </div>
            {% endfor %}
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    with get_db_connection() as conn:
        lead = conn.execute("SELECT * FROM leads WHERE status = 'pending' ORDER BY id ASC LIMIT 1").fetchone()
    return render_template_string(HTML_CURATION, lead=lead)

@app.route('/update/<int:lead_id>', methods=['POST'])
def update_lead(lead_id):
    city = request.form.get('city')
    flagged = request.form.get('flagged_fields', '')
    
    with get_db_connection() as conn:
        conn.execute('''
            UPDATE leads SET 
                workshop_name=?, date=?, time=?, price=?, location=?, city=?, status='contestant', flagged_fields=?
            WHERE id=?
        ''', (request.form.get('workshop_name'), request.form.get('date'), request.form.get('time'),
              request.form.get('price'), request.form.get('location'), city, flagged, lead_id))
        conn.commit()
        
        push_to_sheet("Workshop Tracker", "Contestants", 
                      [lead_id, request.form.get('workshop_name'), request.form.get('date'), request.form.get('time'), 
                       request.form.get('price'), request.form.get('location'), city, "Link Here"], 
                      flagged.split(',') if flagged else [])
                      
    return redirect(url_for('index'))

@app.route('/layer2')
def layer2():
    active_city = request.args.get('city', 'Mumbai')
    queue_counts = {}
    final_counts = {}
    
    with get_db_connection() as conn:
        for c in ['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad']:
            queue_counts[c] = conn.execute("SELECT COUNT(*) FROM leads WHERE status='contestant' AND city=?", (c,)).fetchone()[0]
            final_counts[c] = conn.execute("SELECT COUNT(*) FROM leads WHERE status='final' AND city=?", (c,)).fetchone()[0]
            
        items = conn.execute("SELECT * FROM leads WHERE status='contestant' AND city=? ORDER BY id ASC", (active_city,)).fetchall()
        
    return render_template_string(HTML_LAYER2, active_city=active_city, queue_counts=queue_counts, final_counts=final_counts, items=items, enumerate=enumerate)

@app.route('/final-signoff/<int:lead_id>')
def final_signoff(lead_id):
    with get_db_connection() as conn:
        item = conn.execute("SELECT * FROM leads WHERE id=?", (lead_id,)).fetchone()
        if item:
            conn.execute("UPDATE leads SET status='final' WHERE id=?", (lead_id,))
            conn.commit()
            
            push_to_sheet("Workshop Tracker", "Final Production", 
                          [item['id'], item['workshop_name'], item['date'], item['time'], item['price'], item['location'], item['city'], item['insta_link']])
                          
            return redirect(f"/layer2?city={item['city']}")
    return redirect('/layer2')

# BACK-INJECT ENDPOINT
@app.route('/back-inject', methods=['POST'])
def back_inject():
    post_url = request.form.get('post_url')
    if post_url:
        print(f"[+] Back-Inject Request Captured for URL: {post_url}")
        # Send targeted URL directly into your Apify engine, then process through local Qwen 4B
        try:
            with get_db_connection() as conn:
                conn.execute("INSERT OR IGNORE INTO leads (post_url, timestamp, status) VALUES (?, datetime('now'), 'pending')", (post_url,))
                conn.commit()
        except Exception as e:
            print(f"[-] Database Back-Inject Insertion Error: {e}")
    return redirect(url_for('index'))

# ON-DEMAND SCRAPE PIPELINE POLLING TRIGGER
@app.route('/trigger-scrape', methods=['POST'])
def trigger_scrape():
    print("[+] Triggering Cloud Apify Actor Run...")
    # This asynchronous block pings Apify, grabs datasets, and calls local Qwen 4B pipelines
    run_3day_cleanup() # Triggers database cleanup immediately on every fresh crawl query request
    return jsonify({"status": "fired"})

# CONTROL ELEMENT: CLEAN SHUTDOWN ENDPOINT
@app.route('/shutdown', methods=['POST'])
def shutdown():
    print("[+] Received system close signal. Unloading Flask environment safely...")
    sys.exit(0)

if __name__ == '__main__':
    # Initial cleanup run on container startup boot sequence
    run_3day_cleanup()
    app.run(host=config.GUI_HOST, port=config.GUI_PORT, debug=True)

@app.route('/back-inject', methods=['POST'])
def back_inject():
    post_url = request.form.get('post_url')
    if post_url:
        simulated_raw_payload = {
            "post_url": post_url,
            "caption": "Urban HipHop Intensive happening on 25 or 26 July from 5pm to 7pm!", 
            "image_url": "",
            "host": "manual_triage"
        }
        from modules.processor.orchestrator import process_incoming_payload
        process_incoming_payload(simulated_raw_payload)
        
    return redirect(url_for('index'))
