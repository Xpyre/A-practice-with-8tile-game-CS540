import heapq

GOAL_STATE = [1, 2, 3, 4, 5, 6, 7, 0, 0]


def get_manhattan_distance(from_state, to_state=GOAL_STATE):
    distance = 0
    goal_pos = {}
    for idx, val in enumerate(to_state):
        if val != 0:
            goal_pos[val] = (idx // 3, idx % 3)
    for idx, val in enumerate(from_state):
        if val == 0:
            continue
        r, c = divmod(idx, 3)
        gr, gc = goal_pos[val]
        distance += abs(r - gr) + abs(c - gc)
    return distance


def get_count_heuristic(from_state, to_state=(1, 2, 3, 4, 5, 6, 7, 0, 0)):
    num_incorrect_count = 0
    for i, val in enumerate(from_state):
        if val != to_state[i]:
            num_incorrect_count += 1
    return num_incorrect_count


def get_succ(state):
    succ_states = []
    zero_indices = [i for i, v in enumerate(state) if v == 0]

    def neighbors(idx):
        r, c = divmod(idx, 3)
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                yield nr * 3 + nc

    seen = set()
    for zi in zero_indices:
        for ni in neighbors(zi):
            if state[ni] == 0:
                continue
            new_state = list(state)
            new_state[zi], new_state[ni] = new_state[ni], new_state[zi]
            t = tuple(new_state)
            if t not in seen:
                seen.add(t)
                succ_states.append(new_state)
    return sorted(succ_states)


def print_succ(state):
    succ_states = get_succ(state)
    for succ_state in succ_states:
        print(succ_state, "h={}".format(get_manhattan_distance(succ_state)))


def print_count_succ(state):
    succ_states = get_succ(state)
    for succ_state in succ_states:
        print(succ_state, "h={}".format(get_count_heuristic(succ_state)))


def solve(state, goal_state=GOAL_STATE):
    start = list(state)
    goal = list(goal_state)
    pq = []
    h0 = get_manhattan_distance(start, goal)
    g0 = 0
    heapq.heappush(pq, (g0 + h0, start, (g0, h0, -1)))
    best_g = {tuple(start): 0}
    nodes = []
    max_length = 1
    goal_index = None

    while pq:
        if len(pq) > max_length:
            max_length = len(pq)
        f, current, (g, h, parent_idx) = heapq.heappop(pq)
        current_t = tuple(current)
        if g != best_g.get(current_t, None):
            continue
        idx = len(nodes)
        nodes.append((current, h, g, parent_idx))
        if current == goal:
            goal_index = idx
            break
        for succ in get_succ(current):
            succ_t = tuple(succ)
            new_g = g + 1
            if succ_t in best_g and new_g >= best_g[succ_t]:
                continue
            h_succ = get_manhattan_distance(succ, goal)
            best_g[succ_t] = new_g
            new_f = new_g + h_succ
            heapq.heappush(pq, (new_f, succ, (new_g, h_succ, idx)))

    state_info_list = []
    if goal_index is not None:
        idx = goal_index
        while idx != -1:
            state_i, h_i, g_i, parent_idx = nodes[idx]
            state_info_list.append((state_i, h_i, g_i))
            idx = parent_idx
        state_info_list.reverse()

    for state_info in state_info_list:
        current_state = state_info[0]
        h = state_info[1]
        move = state_info[2]
        print(current_state, "h={}".format(h), "moves: {}".format(move))
    print("Max queue length: {}".format(max_length))


if __name__ == "__main__":
    solve([4, 3, 0, 5, 1, 6, 7, 2, 0])
    print()
