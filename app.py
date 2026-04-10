from flask import Flask, render_template, request, jsonify
import copy

app = Flask(__name__)

# In-memory storage for processes
# Each process: {"pid": str, "arrival": int, "burst": int, "priority": int}
processes = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/process', methods=['GET', 'POST', 'DELETE'])
def manage_processes():
    global processes
    if request.method == 'POST':
        data = request.get_json()
        # Basic validation
        if not all(k in data for k in ("pid", "arrival", "burst", "priority")):
            return jsonify({"error": "Missing fields"}), 400
        
        processes.append({
            "pid": data["pid"],
            "arrival": int(data["arrival"]),
            "burst": int(data["burst"]),
            "priority": int(data["priority"]),
            "remaining_burst": int(data["burst"]),
            "initial_priority": int(data["priority"])
        })
        return jsonify({"message": "Process added", "processes": processes}), 201
    
    elif request.method == 'DELETE':
        processes = []
        return jsonify({"message": "Processes reset"}), 200
    
    return jsonify(processes)

@app.route('/api/simulate', methods=['POST'])
def simulate():
    if not processes:
        return jsonify({"error": "No processes to simulate"}), 400

    # Work on a copy to keep original data intact
    sim_processes = copy.deepcopy(processes)
    for p in sim_processes:
        p["remaining_burst"] = p["burst"]
        p["current_priority"] = p["priority"]
        p["completion_time"] = 0
        p["waiting_time"] = 0
        p["turnaround_time"] = 0

    n = len(sim_processes)
    completed = 0
    current_time = 0
    timeline = [] # List of {time, pid, priorities}
    gantt_chart = [] # List of {time, pid}

    while completed < n:
        # 1. Get available processes
        available = [p for p in sim_processes if p["arrival"] <= current_time and p["remaining_burst"] > 0]
        
        if not available:
            # CPU Idle
            timeline.append({
                "time": current_time,
                "pid": "IDLE",
                "priorities": {p["pid"]: p["current_priority"] for p in sim_processes if p["remaining_burst"] > 0 and p["arrival"] <= current_time}
            })
            gantt_chart.append({"time": current_time, "pid": "IDLE"})
            current_time += 1
            continue

        # 2. Pick process with highest priority (lowest value)
        # If priority is same, pick earliest arrival (FCFS)
        current_process = min(available, key=lambda x: (x["current_priority"], x["arrival"]))
        
        # 3. Capture state for visualization
        timeline.append({
            "time": current_time,
            "pid": current_process["pid"],
            "priorities": {p["pid"]: p["current_priority"] for p in sim_processes if p["remaining_burst"] > 0 and p["arrival"] <= current_time}
        })
        gantt_chart.append({"time": current_time, "pid": current_process["pid"]})

        # 4. Execute for 1 time unit
        current_process["remaining_burst"] -= 1
        current_time += 1

        # 5. Apply Aging to other waiting processes
        for p in sim_processes:
            # Process is waiting if it has arrived, is not completed, and is not the current running process
            if p["arrival"] < current_time and p["remaining_burst"] > 0 and p["pid"] != current_process["pid"]:
                p["current_priority"] = max(0, p["current_priority"] - 1)

        # 6. Check if completed
        if current_process["remaining_burst"] == 0:
            completed += 1
            current_process["completion_time"] = current_time
            current_process["turnaround_time"] = current_process["completion_time"] - current_process["arrival"]
            current_process["waiting_time"] = current_process["turnaround_time"] - current_process["burst"]

    # Calculate averages
    avg_wt = sum(p["waiting_time"] for p in sim_processes) / n
    avg_tat = sum(p["turnaround_time"] for p in sim_processes) / n

    return jsonify({
        "timeline": timeline,
        "gantt_chart": gantt_chart,
        "final_stats": sim_processes,
        "averages": {
            "avg_waiting_time": avg_wt,
            "avg_turnaround_time": avg_tat
        }
    })

if __name__ == '__main__':
    app.run(debug=True)
