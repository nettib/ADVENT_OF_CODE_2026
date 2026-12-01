with open("test.txt") as f:
    ids = [int(line) for line in f if line.strip()]


def get_most_common_ids(ids: list[int]) -> int:
    track = {}

    for id in ids:
        if id not in track:
            track[id] = 0
        track[id] += 1

    _ids = []

    for id, count in track.items():
        _ids.append([id, count])

    ans = 1
    for id, _ in sorted(_ids, key=lambda _ids: _ids[-1], reverse=True)[:3]:
        ans *= id

    return ans


print(get_most_common_ids(ids))
