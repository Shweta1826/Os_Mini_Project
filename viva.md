# 🎓 Viva Preparation Guide: Aging-Based Priority Scheduling

This guide contains frequently asked questions (FAQs) and key concepts for your OS project viva.

---

## 1. What is Priority Scheduling?
Priority scheduling is an algorithm where each process is assigned a priority value. The CPU is allocated to the process with the highest priority. In most systems:
- A **smaller** integer value (e.g., 0) represents the **highest** priority.
- A **larger** integer value (e.g., 20) represents a **lower** priority.

---

## 2. What is the difference between Preemptive and Non-Preemptive Priority Scheduling?
- **Non-Preemptive**: Once a process starts, it will complete its entire burst time before the CPU is allocated to another process.
- **Preemptive**: If a new process arrives with a higher priority than the currently running process, the CPU is immediately taken from the current process and given to the new one. (This simulator implements **Preemptive** scheduling).

---

## 3. What is "Starvation" (Indefinite Blocking)?
Starvation occurs when a low-priority process is kept waiting indefinitely because higher-priority processes keep arriving and taking over the CPU. The low-priority process stays in the ready queue but never gets executed.

---

## 4. What is "Aging" and how does it solve Starvation?
**Aging** is a technique that gradually increases the priority of processes that sit in the ready queue for a long time. 
- In our project, every 1 time unit, we decrement the priority value of waiting processes.
- This ensures that a process that has been waiting for a long time will eventually become the "highest priority" process and finally get executed.

---

## 5. How are Waiting Time (WT) and Turnaround Time (TAT) calculated?
- **Turnaround Time (TAT)**: The total time from process arrival to its completion.
  - $TAT = Completion Time - Arrival Time$.
- **Waiting Time (WT)**: The total time a process spent waiting in the ready queue.
  - $WT = TAT - Burst Time$.

---

## 6. Explain the Flask Backend logic in your project.
- The backend identifies available processes at each time unit.
- It uses Python's `min()` function to pick the process with the lowest priority value.
- It iterates through the list of waiting processes and decrements their `current_priority`.
- It returns a `timeline` of JSON objects to the frontend for step-by-step animation.

---

## 7. Why did you use Tailwind CSS and JavaScript for the UI?
- **Tailwind CSS** allowed for a "premium" design without writing thousands of lines of custom CSS. 
- **JavaScript (Fetch API)** is used to communicate with the Python backend without refreshing the page.
- **SetInterval** is used to "replay" the simulation data from the server, creating a live animation effect for the Gantt chart.

---

## 8. What is the Time Complexity of your simulation algorithm?
The current implementation has a complexity of $O(T \times N)$, where $T$ is the total execution time (sum of burst times) and $N$ is the number of processes. This is efficient for a simulator showing step-by-step progress.
