import math
import heapq

INF = 10**12


def read_graph(filename):

    with open(filename, "r") as f:
        tokens = f.read().split()

    it = iter(tokens)
    n = int(next(it))
    m = int(next(it))

    dist = [[INF] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dist[i][i] = 0.0

    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        w = float(next(it))
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w

    return n, dist


def mst_cost(nodes, dist):

    if len(nodes) <= 1:
        return 0.0

    in_mst = set()
    start = nodes[0]
    in_mst.add(start)
    remaining = set(nodes[1:])
    total_cost = 0.0

    while remaining:
        best_v = None
        best_w = INF

        for u in in_mst:
            for v in remaining:
                w = dist[u][v]
                if w < best_w:
                    best_w = w
                    best_v = v

        if best_v is None or best_w >= INF:
            return INF

        total_cost += best_w
        in_mst.add(best_v)
        remaining.remove(best_v)

    return total_cost


def heuristic(current, visited_mask, start, n, dist):

    S = [i for i in range(1, n + 1) if not (visited_mask & (1 << (i - 1)))]
    node_set = set(S)
    node_set.add(start)
    return mst_cost(list(node_set), dist)


def tsp_astar(start, n, dist):

    ALL_VISITED = (1 << n) - 1

    heap = []

    start_mask = 1 << (start - 1)
    h0 = heuristic(start, start_mask, start, n, dist)
    heapq.heappush(heap, (h0, 0.0, start, start_mask, [start]))

    best_g = {}

    while heap:
        f, g, u, mask, path = heapq.heappop(heap)

        key = (u, mask)
        if key in best_g and g > best_g[key] + 1e-9:
            continue


        if mask == ALL_VISITED and u == start and len(path) == n + 1:
            return path, g

        for v in range(1, n + 1):
            w = dist[u][v]
            if w >= INF:
                continue

            if v == start:
                if mask != ALL_VISITED:
                    continue
            else:
                bit = 1 << (v - 1)
                if mask & bit:
                    continue

            new_mask = mask | (1 << (v - 1))
            new_g = g + w
            new_path = path + [v]
            key2 = (v, new_mask)

            if key2 in best_g and new_g >= best_g[key2] - 1e-9:
                continue

            best_g[key2] = new_g
            h = heuristic(v, new_mask, start, n, dist)
            heapq.heappush(heap, (new_g + h, new_g, v, new_mask, new_path))

    return None, math.inf


def main():
    filename = "graph.txt"

    n, dist = read_graph(filename)

    start = 1

    path, cost = tsp_astar(start, n, dist)

    if path is None:
        print("Not fond Hamiltonian cicle.")
    else:

        cycle_nodes = path[:-1]
        cycle_str = " ".join(str(v) for v in cycle_nodes)

        if abs(cost - round(cost)) < 1e-9:
            cost_out = int(round(cost))
        else:
            cost_out = cost

        print(f"{cycle_str} {cost_out}")


if __name__ == "__main__":
    main()
