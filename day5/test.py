import sys

filename = sys.argv[1]


def process_file(filename):
    with open(filename, mode="r") as file:
        contents = [_.strip() for _ in file.readlines()]
        ranges = []
        i = 0
        while contents[i]:
            ranges.append(contents.pop(0))
        return ranges, [_ for _ in contents if _]


def p2():
    ranges, ids = process_file(filename)

    # Convert "u-v" → (u, v)
    ranges = [tuple(map(int, r.split("-"))) for r in ranges]

    # Sort by start
    ranges.sort(key=lambda x: x[0])

    # Merge overlapping intervals
    merged = []
    for start, end in ranges:
        if not merged:
            merged.append((start, end))
            continue

        last_start, last_end = merged[-1]

        # Check overlap or touching: [start, end] intersects with [last_start, last_end]
        if start <= last_end + 1:
            # Merge
            merged[-1] = (last_start, max(last_end, end))
        else:
            # No overlap, new interval
            merged.append((start, end))

    # Compute total length
    ans = sum(end - start + 1 for start, end in merged)

    print("Merged ranges:", merged)
    print("Count:", len(merged))
    print("Answer:", ans)


p2()
