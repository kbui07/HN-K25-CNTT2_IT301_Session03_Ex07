
"""Tính số dư tiết kiệm online tự tái tục trên ví MoMo."""


def balance_after(principal, rate, years):
    if years == 0:
        return principal
    previous_balance = balance_after(principal, rate, years - 1)
    return previous_balance + previous_balance * rate // 100


def history(principal, rate, years):
    if years == 0:
        return [principal]
    balances = history(principal, rate, years - 1)
    previous_balance = balances[-1]
    next_balance = previous_balance + previous_balance * rate // 100

    balances.append(next_balance)

    return balances


if __name__ == "__main__":
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 1 năm:", balance_after(10000000, 6, 1))
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 3 năm:", balance_after(10000000, 6, 3))
    print("Lịch sử 3 năm:", history(10000000, 6, 3))
    print("Rút ngay trong năm đầu (0 năm):", balance_after(10000000, 6, 0))
