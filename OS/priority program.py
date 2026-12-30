processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

time = 0
total_wt = 0
total_tat = 0

print("Priority Scheduling")
print("PID\tCT\tWT\tTAT")

while processes:

    ready = []

    for p in processes:

        if p[1] <= time:
            ready.append(p)

    if not ready:
        time = time + 1
        continue

    p = min(ready, key=lambda x: x[3])

    pid, at, bt, priority = p

    time = time + bt

    ct = time
    tat = ct - at
    wt = tat - bt

    total_wt = total_wt + wt
    total_tat = total_tat + tat

    print(pid, ct, wt, tat, sep="\t")

    processes.remove(p)

print("Average WT:", total_wt / 4)
print("Average TAT:", total_tat / 4)