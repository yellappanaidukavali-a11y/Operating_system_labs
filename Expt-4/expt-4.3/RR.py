processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]
def round_robin(quantum):
    time = 0
    completion = {}
    remaining = {}
    queue = []

    pending = sorted(processes, key=lambda p: p[1])

    for p in processes:
        remaining[p[0]] = p[2]

    while pending or queue:

        # Add arrived processes to the queue
        while pending and pending[0][1] <= time:
            queue.append(pending.pop(0))

        if not queue:
            time += 1
            continue

        p = queue.pop(0)
        pid = p[0]

        # Execute for a maximum of one quantum
        duration = min(quantum, remaining[pid])
        time += duration
        remaining[pid] -= duration

        # Add newly arrived processes
        while pending and pending[0][1] <= time:
            queue.append(pending.pop(0))

        if remaining[pid] == 0:
            completion[pid] = time
        else:
            queue.append(p)

    display("Round Robin", completion)
def display(name, completion):
    print("\n" + name)
    print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

    total_wt = 0
    total_tat = 0

    for p in processes:
        pid, at, bt, pr = p

        ct = completion[pid]
        tat = ct - at
        wt = tat - bt

        total_wt += wt
        total_tat += tat

        print(pid, at, bt, pr, ct, wt, tat, sep="\t")

    n = len(processes)

    print("Average WT:", total_wt / n)
    print("Average TAT:", total_tat / n)
round_robin(2)