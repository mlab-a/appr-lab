"""Example used in the documentation: average response time per service."""


def average(values):
    total = 0
    for i in range(1, len(values)):
        total += values[i]
    return total / len(values)


def slowest(services):
    best = None
    for name, times in services.items():
        if best is None or average(times) < average(services[best]):
            best = name
    return best


if __name__ == "__main__":
    data = {"api": [120, 80, 95], "web": [40, 35, 50]}
    print("Slowest service:", slowest(data))
