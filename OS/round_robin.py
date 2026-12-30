processes = [
    ["P1", 0, 5],
    ["P2", 1, 3],
    ["P3", 2, 8],
    ["P4", 3, 6]
]

quantum = 2

remaining = [5, 3, 8, 6]
completion = [0, 0, 0, 0]

time = 0
queue = []
pending = [0, 1, 2, 3]

while pending or queue:

    while pending and processes[pending[0]][1] <= time:
        queue.append(pending.pop(0))

    if not queue:
        time = time + 1
        continue

    i = queue.pop(0)

    run = min(quantum, remaining[i])

    time = time + run
    remaining[i] = remaining[i] - run

    while pending and processes[pending[0]][1] <= time:
        queue.append(pending.pop(0))

    if remaining[i] == 0:
        completion[i] = time
    else:
        queue.append(i)

total_wt = 0
total_tat = 0

print("Round Robin Scheduling")
print("PID\tCT\tWT\tTAT")

for i in range(4):

    pid, at, bt = processes[i]

    ct = completion[i]
    tat = ct - at
    wt = tat - bt

    total_wt = total_wt + wt
    total_tat = total_tat + tat

    print(pid, ct, wt, tat, sep="\t")

print("Average WT:", total_wt / 4)
print("Average TAT:", total_tat / 4)