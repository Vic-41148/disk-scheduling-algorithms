# Disk Scheduling Algorithms - OS Lab Assignment 4

## Student Details
- **Name:** Aditya Shibu
- **Roll Number:** 2401201047
- **Course:** BCA (AI & DS)
- **University:** K.R. Mangalam University, School of Engineering & Technology
- **Subject:** Operating System Lab (ENCA252)
- **Submitted To:** Dr. Jyoti Yadav

## Overview
Implementation of 4 common disk scheduling algorithms used by operating systems to manage the order of I/O requests to the disk.

## Algorithms & Execution

### 1. FCFS (First-Come, First-Served)
Requests are processed in the order they arrive.
![FCFS](screenshots/1.jpg)

### 2. SSTF (Shortest Seek Time First)
Processes the request closest to the current head position.
![SSTF](screenshots/2.jpg)

### 3. SCAN (Elevator Algorithm)
Head moves in one direction to the end, then reverses.
![SCAN](screenshots/3.jpg)

### 4. C-SCAN (Circular SCAN)
Head moves in one direction to the end, then jumps back to the beginning.
![C-SCAN](screenshots/4.jpg)

---

## 📊 Performance Comparison
Summary of total seek time for each algorithm.
![Comparison](screenshots/5.jpg)

---

## 🚀 Usage
Run the script using Python 3:

```bash
python3 main.py
```

Provide the request queue, initial head position, and disk size as prompted.

Alternatively, pass arguments:
```bash
python3 main.py "98 183 37 122 14 124 65 67" 53 200
```

## Sample Output
```text
--- FCFS Disk Scheduling ---
Step  | From  | To    | Seek Distance  
-----------------------------------
1     | 53    | 98    | 45             
2     | 98    | 183   | 85             
...
=============================================
Algorithm            | Total Seek Time
---------------------------------------------
FCFS                 | 640            
SSTF                 | 236            
SCAN                 | 331            
C-SCAN               | 382            
=============================================
```
