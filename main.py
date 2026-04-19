"""
Student Details:
- Name: Aditya Shibu
- Roll Number: 2401201047
- Course: BCA (AI & DS)
- University: K.R. Mangalam University, School of Engineering & Technology
- Subject: Operating System Lab (ENCA252)
- Submitted To: Dr. Jyoti Yadav
"""

import sys

def fcfs(requests, head):
    print("\n--- FCFS Disk Scheduling ---")
    current = head
    total_seek = 0
    sequence = [head]
    print(f"{'Step':<5} | {'From':<5} | {'To':<5} | {'Seek Distance':<15}")
    print("-" * 35)
    for i, req in enumerate(requests):
        distance = abs(req - current)
        total_seek += distance
        print(f"{i+1:<5} | {current:<5} | {req:<5} | {distance:<15}")
        current = req
        sequence.append(req)
    print(f"Total Seek Time: {total_seek}")
    return total_seek, sequence

def sstf(requests, head):
    print("\n--- SSTF Disk Scheduling ---")
    current = head
    total_seek = 0
    sequence = [head]
    pending = requests.copy()
    step = 1
    print(f"{'Step':<5} | {'From':<5} | {'To':<5} | {'Seek Distance':<15}")
    print("-" * 35)
    while pending:
        closest = min(pending, key=lambda x: abs(x - current))
        distance = abs(closest - current)
        total_seek += distance
        print(f"{step:<5} | {current:<5} | {closest:<5} | {distance:<15}")
        current = closest
        sequence.append(closest)
        pending.remove(closest)
        step += 1
    print(f"Total Seek Time: {total_seek}")
    return total_seek, sequence

def scan(requests, head, disk_size, direction="up"):
    print(f"\n--- SCAN Disk Scheduling ({direction}) ---")
    current = head
    total_seek = 0
    sequence = [head]
    reqs = sorted(requests.copy())
    
    left = [r for r in reqs if r < head]
    right = [r for r in reqs if r >= head]
    
    path = []
    if direction == "up":
        path = right + [disk_size - 1] + left[::-1]
    else:
        path = left[::-1] + [0] + right
    
    step = 1
    print(f"{'Step':<5} | {'From':<5} | {'To':<5} | {'Seek Distance':<15}")
    print("-" * 35)
    for req in path:
        distance = abs(req - current)
        total_seek += distance
        print(f"{step:<5} | {current:<5} | {req:<5} | {distance:<15}")
        current = req
        sequence.append(req)
        step += 1
    print(f"Total Seek Time: {total_seek}")
    return total_seek, sequence

def cscan(requests, head, disk_size):
    print("\n--- C-SCAN Disk Scheduling ---")
    current = head
    total_seek = 0
    sequence = [head]
    reqs = sorted(requests.copy())
    
    left = [r for r in reqs if r < head]
    right = [r for r in reqs if r >= head]
    
    # Logic: Head to Max, then jump to 0, then to remaining
    path = right + [disk_size - 1, 0] + left
    
    step = 1
    print(f"{'Step':<5} | {'From':<5} | {'To':<5} | {'Seek Distance':<15}")
    print("-" * 35)
    for req in path:
        distance = abs(req - current)
        total_seek += distance
        print(f"{step:<5} | {current:<5} | {req:<5} | {distance:<15}")
        current = req
        sequence.append(req)
        step += 1
    print(f"Total Seek Time: {total_seek}")
    return total_seek, sequence

def main():
    try:
        if len(sys.argv) > 1:
            req_str = sys.argv[1]
            head = int(sys.argv[2])
            disk_size = int(sys.argv[3])
            requests = [int(x) for x in req_str.split()]
        else:
            req_str = input("Enter request queue (space separated): ")
            requests = [int(x) for x in req_str.split()]
            head = int(input("Enter initial head position: "))
            disk_size = int(input("Enter disk size (max tracks): "))
    except (ValueError, IndexError):
        print("Usage: python3 main.py \"98 183 37 122 14 124 65 67\" 53 200")
        return

    results = {}
    results["FCFS"], _ = fcfs(requests, head)
    results["SSTF"], _ = sstf(requests, head)
    results["SCAN"], _ = scan(requests, head, disk_size)
    results["C-SCAN"], _ = cscan(requests, head, disk_size)

    print("\n" + "="*45)
    print(f"{'Algorithm':<20} | {'Total Seek Time':<15}")
    print("-" * 45)
    for algo, seek in results.items():
        print(f"{algo:<20} | {seek:<15}")
    print("="*45)

if __name__ == "__main__":
    main()
