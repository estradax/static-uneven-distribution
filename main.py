import pandas as pd


def static_uneven_distribution(total_tasks, server_weights):
    """
    simulates task distribution based on static weights.
    """
    servers = list(server_weights.keys())
    weights = list(server_weights.values())
    total_weight = sum(weights)

    # calculate target ideal distribution based on weights
    ideal_distribution = {
        s: (w / total_weight) * total_tasks
        for s, w in server_weights.items()
    }

    # static allocation logic
    allocations = {server: 0 for server in servers}
    task_log = []

    for i in range(1, total_tasks + 1):
        # determine which server should take the task based on current vs ideal ratio
        # (weighted round robin approach)
        # assigned_server = servers[i % len(servers)]  # simple uneven simulation

        # a more precise weighted static logic:
        # task execution step: find the server that is furthest behind its target share
        current_choice = None
        max_diff = -1
        for s in servers:
            target_share = (server_weights[s] / total_weight) * i
            diff = target_share - allocations[s]
            if diff > max_diff:
                max_diff = diff
                current_choice = s

        # execute task assignment: increment the load for the chosen server
        allocations[current_choice] += 1

        # check if we've hit the ideal distribution point
        is_ideal = all(allocations[s] == (server_weights[s] / total_weight) * i
                       for s in servers)

        task_log.append({
            "Task_ID": i,
            "Assigned_to": current_choice,
            "Current_State": dict(allocations),
            "Ideal_Reached": "YES" if is_ideal else "no"
        })

    return pd.DataFrame(task_log), ideal_distribution


# execution
n_tasks = 16
weights = {"Server_A": 5, "Server_B": 2, "Server_C": 1}  # total weight = 8
results, ideal_target = static_uneven_distribution(n_tasks, weights)

print("--- distribution execution log ---")
print(results[['Task_ID', 'Assigned_to', 'Ideal_Reached']])
print("\n--- final allocation vs ideal ---")
print(f"final: {results.iloc[-1]['Current_State']}")
print(f"ideal: {ideal_target}")
