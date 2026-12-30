processes = [
    ["P1", 0, 5],
    ["P2", 1, 3],
    ["P3", 2, 8],
    ["P4", 3, 6]
]

time = 0
total_wt = 0
total_tat = 0

print("FCFS Scheduling")
print("PID\tCT\tWT\tTAT")

for p in processes:

    pid, at, bt = p

    time = max(time, at)
    time = time + bt

    ct = time
    tat = ct - at
    wt = tat - bt

    total_wt = total_wt + wt
    total_tat = total_tat + tat

    print(pid, ct, wt, tat, sep="\t")

print("Average WT:", total_wt / 4)
print("Average TAT:", total_tat / 4)