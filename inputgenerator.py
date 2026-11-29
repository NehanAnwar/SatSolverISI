
import random


def generate_graph(vertices, probability, rng):
    edges = set()

    for i in vertices:
        for j in vertices:
            if i < j and rng.random() < probability:
                edges.add((i, j))

    return edges


def generate_instance(pattern_size, host_size, probability, seed=42):
    rng = random.Random(seed)

    pattern_vertices = list(range(1, pattern_size + 1))
    host_vertices = list(range(1, host_size + 1))

    pattern_edges = generate_graph(pattern_vertices, probability, rng)

    # Randomly select which Host vertices will contain the induced copy of the Pattern.
    embedding = rng.sample(host_vertices, pattern_size)


    # Map pattern vertices to host vertices (eq. to var(p,h))
    mapping = {pattern_vertices[i]: embedding[i] for i in range(pattern_size)}

    host_edges = set()

    # Construct Host
    for i in host_vertices:
        for j in host_vertices:
            if i >= j:
                continue

            # If both vertices belong to the embedded Pattern, preserve exactly the same adjacency relationship.
            if i in embedding and j in embedding:

                # Find their corresponding Pattern vertices
                p_i = next(p for p, h in mapping.items() if h == i)
                p_j = next(p for p, h in mapping.items() if h == j)

                if (p_i, p_j) in pattern_edges or (p_j,p_i) in pattern_edges:
                    host_edges.add((i, j))

            else:
                # adding random edges to the Host
                if rng.random() < probability:
                    host_edges.add((i, j))

    return pattern_vertices, pattern_edges, host_vertices, host_edges


def write_instance(filename, pattern_vertices, pattern_edges,host_vertices, host_edges):

    with open(filename, "w") as file:

        # Pattern vertices
        file.write(" ".join(map(str, pattern_vertices)) + "\n")

        # Host vertices
        file.write(" ".join(map(str, host_vertices)) + "\n\n")

        # Pattern edges
        for i, j in sorted(pattern_edges):
            file.write(f"{i} {j}\n")

        file.write("#####\n")

        # Host edges
        for i, j in sorted(host_edges):
            file.write(f"{i} {j}\n")

        file.write("#####")


PATTERN_SIZE = 30
HOST_SIZE = 40
EDGE_PROBABILITY = 0.5
SEED = 42

OUTPUT_FILE = "generated.in"

P_vertices, P_edges, H_vertices, H_edges = generate_instance(
    pattern_size=PATTERN_SIZE,
    host_size=HOST_SIZE,
    probability=EDGE_PROBABILITY,
    seed=SEED
)

write_instance(OUTPUT_FILE,P_vertices,P_edges,H_vertices,H_edges)

print("generation successful")
print("Output file:", OUTPUT_FILE)
print("Pattern vertices:", len(P_vertices))
print("Pattern edges:", len(P_edges))
print("Host vertices:", len(H_vertices))
print("Host edges:", len(H_edges))
