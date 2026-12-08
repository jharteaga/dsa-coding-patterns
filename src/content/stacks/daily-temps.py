# #region brute
def daily_temperatures_brute(temps: list[int]) -> list[int]:
    wait = [0] * len(temps)
    for i in range(len(temps)):
        for j in range(i + 1, len(temps)):
            if temps[j] > temps[i]:
                wait[i] = j - i
                break
    return wait
# #endregion

# #region stack
def daily_temperatures(temps: list[int]) -> list[int]:
    wait = [0] * len(temps)
    stack: list[int] = []  # indices of days still waiting for a warmer day
    for i in range(len(temps)):
        # Today answers every waiting day that is colder than today.
        while stack and temps[stack[-1]] < temps[i]:
            day = stack.pop()  # @resolve
            wait[day] = i - day
        stack.append(i)  # today now waits for its own warmer day  # @push
    return wait  # @done
# #endregion
