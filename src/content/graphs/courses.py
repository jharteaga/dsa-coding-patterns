# #region rescan
def can_finish_rescan(n: int, prerequisites: list[list[int]]) -> bool:
    done = [False] * n
    finished = 0
    progress = True
    # Keep looking for any course whose prerequisites are all done.
    while progress:
        progress = False
        for course in range(n):
            if done[course]:
                continue
            # Scans the WHOLE prerequisite list for this one course.
            ready = all(c != course or done[pre] for c, pre in prerequisites)
            if ready:
                done[course] = True
                finished += 1
                progress = True
    return finished == n
# #endregion

# #region kahn
def can_finish(n: int, prerequisites: list[list[int]]) -> bool:
    unlocks: list[list[int]] = [[] for _ in range(n)]  # pre -> courses it unlocks
    missing = [0] * n  # course -> prerequisites not yet done
    for course, pre in prerequisites:
        unlocks[pre].append(course)
        missing[course] += 1  # @build

    ready = [c for c in range(n) if missing[c] == 0]  # courses that can be taken right now  # @ready

    taken = 0
    while ready:
        course = ready.pop()  # @take
        taken += 1
        for nxt in unlocks[course]:
            missing[nxt] -= 1  # one prerequisite fewer  # @unlock
            if missing[nxt] == 0:
                ready.append(nxt)
    return taken == n  # courses stuck in a cycle never become ready  # @done
# #endregion
