"""001 v0.1 | Replay the recorded decisions, or settle one round from four integers."""
import sys

BASE = (30, 0, 100, 100)
RUN = [
    # fare, bonus, requests, active cars
    (32, 2, 90, 100),
    (32, 0, 100, 90),
    (32, 2, 90, 90),
]


def settle(fare, bonus, requests, cars):
    if fare not in (28, 30, 32) or bonus not in (0, 2, 4):
        raise ValueError("fare: 28/30/32, bonus: 0/2/4")
    if any(x not in range(80, 121, 10) for x in (requests, cars)):
        raise ValueError("requests and cars: 80/90/100/110/120")
    trips = min(requests, cars)
    pickup = 15 * requests / cars
    payout = trips * (24 + bonus)
    margin = fare * trips - payout
    net = payout - 10 * cars + 13 * (120 - cars)
    return trips, round(pickup, 2), margin, net


if __name__ == "__main__":
    rows = [tuple(map(int, sys.argv[1:]))] if len(sys.argv) > 1 else [BASE, *RUN]
    print("fare bonus requests cars trips pickup_min platform_margin fleet_net")
    for row in rows:
        print(*row, *settle(*row))
