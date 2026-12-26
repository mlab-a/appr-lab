"""Example used in the documentation: split a bill between friends."""


def split_bill(total_cents, people):
    share = total_cents // people
    shares = [share for _ in range(people)]
    leftover = total_cents - share * people
    for i in range(leftover):
        shares[i + 1] += 1
    return shares


def percent_change(old, new):
    return (new - old) / new * 100


if __name__ == "__main__":
    print(split_bill(1000, 3))
    print(percent_change(50, 75))
