# n 桁の数の各桁の和を計算する
# 一桁になるまで繰り返す
# 最終的な結果が一様分布なのかどうかを確かめる

def digit_sum(n):
    """n 桁の数の各桁の和を計算し、一桁になるまで繰り返す"""
    d_sum = 0
    while n > 0:
        d_sum += n % 10
        n //= 10
    if d_sum >= 10:
        return digit_sum(d_sum)
    return d_sum

def count_digit_sum1(n):
    """n桁の数の各桁の和を計算し、その結果の分布をカウントする"""
    distribution = [0] * 10  # 0-9 の各桁和の出現回数を格納
    for i in range(1, 10**n):
        d_sum = digit_sum(i)
        distribution[d_sum] += 1
    return distribution


def count_digit_sum2(n):
    """n桁の数の各桁の和を計算し、その結果の分布をカウントする（効率的な方法）"""
    max_digit_sum = 9 * n
    memo = [[-1] * (max_digit_sum + 1) for _ in range(n + 1)]

    def f(n, d):
        if n <= 0 or d < 0:
            return 0
        if d == 0:
            return 1
        if n == 1:
            return 1 if d <= 9 else 0
        if memo[n][d] != -1:
            return memo[n][d]
        total = 0
        for i in range(max_digit_sum):
            total += f(1, i) * f(n - 1, d - i)
        memo[n][d] = total
        return total

    distribution = [0] * 10
    for d in range(1, max_digit_sum + 1):
        di = f(n, d)
        distribution[digit_sum(d)] += di
    return distribution


if __name__ == "__main__":
    print(digit_sum(9875))
    # print(count_digit_sum1(20))
    print(count_digit_sum2(20))
    print(f"{sum(count_digit_sum2(20)):,}")
