# 🚀 Aging-Based Priority Scheduling Simulator

A modern, web-based operating system simulator designed to demonstrate **Priority Scheduling with Aging**. This project visualizes how CPU scheduling works and how the "Aging" technique prevents process starvation by dynamically increasing the priority of waiting processes.

---

## 🌟 Key Features

- **Dynamic Priority Scheduling**: Uses a preemptive priority algorithm where the process with the highest priority (lowest numerical value) is executed first.
- **Aging Mechanism**: Every time a process waits for 1 unit of time in the ready queue, its priority level is improved (decreased) by 1.
- **Preemptive Execution**: High-priority processes arriving later can preempt currently running lower-priority processes.
- **Live Visualization**:
    - **Animated Gantt Chart**: Watch the execution timeline build step-by-step.
    - **Real-time Status Table**: See priorities changing and statuses (Running, Waiting, Completed) updating live.
- **Statistical Analysis**: Automatically calculates Average Waiting Time and Average Turnaround Time.

---

## 🛠️ Technology Stack

- **Backend**: Python with **Flask** (API-driven architecture)
- **Frontend**: **HTML5**, **Tailwind CSS** (for premium UI), **JavaScript** (Fetch API & DOM Animations)
- **Design**: Clean, responsive layout with glassmorphic cards and smooth transitions.

---

## 📂 Project Structure

- `app.py`: The heart of the project. Contains the Flask server and the core scheduling algorithm logic.
- `templates/index.html`: The interactive dashboard. Handles user input, API communication, and live rendering.
- `viva.md`: A comprehensive guide for viva preparation with FAQs.

---

## 🧠 Core Logic Explained

### 1. The Scheduling Algorithm
At every time unit $t$:
1. The system identifies all processes that have arrived ($arrival \le t$) and are not yet finished.
2. It selects the process with the **lowest priority value** (where 0 is the highest priority).
3. If two processes have the same priority, it uses **FCFS (First Come First Serve)** as a tie-breaker based on arrival time.

### 2. The Aging Mechanism
Aging is a solution to **Starvation**. In a plain priority system, a low-priority process might wait forever if high-priority processes keep arriving.
- In this simulator, for every 1 time unit a process spends in the **Waiting** state, its priority value is **decreased by 1** ($priority = priority - 1$).
- This ensures that over time, any process—no matter how low its initial priority—will eventually become the highest priority process in the system and get its turn to execute.

---

## 🚀 How to Run

1. **Install Flask**:
   ```bash
   pip install flask
   ```
2. **Run the Application**:
   ```bash
   python app.py
   ```
3. **Open in Browser**:
   Navigate to `http://127.0.0.1:5000/`

---

## 📊 Sample Input for Testing

| Process ID | Arrival Time | Burst Time | Initial Priority |
|------------|--------------|------------|------------------|
| P1         | 0            | 10         | 10               |
| P2         | 1            | 5          | 2                |
| P3         | 2            | 5          | 20               |

**Observation**: P2 will preempt P1 at time 1. P3's priority will gradually improve while it waits for P1 and P2 to finish.
