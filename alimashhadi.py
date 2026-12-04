def ways_to_sum(n, k=3, sides=6):
    """تعداد راه‌های رسیدن به مجموع n با k تاس"""
    count = 0
    for i in range(k + 1):
        # اصل شمول-عدم شمول
        val = n - i * sides - 1
        if val >= 0:
            count += (-1)**i * (math.comb(k, i) * math.comb(val, k - 1))
    return count

import math

total_states = 6 ** 3
print(f"{'مجموع':<8}{'تعداد راه':<12}{'احتمال':<12}")
print("-" * 35)
for n in range(3, 19):
    ways = ways_to_sum(n, k=3, sides=6)
    print(f"{n:<8}{ways:<12}{ways/total_states:.4f}")