def average(nums: list[float]) -> float:
    if not nums:
        return 0.0
    return sum(nums) / len(nums)


def clean(text: str) -> str:
    return " ".join(text.strip().lower().split())


print(average([88, 92, 75]))
print(average([]))
print(clean("   Hello    WORLD,   this is   Python!  "))