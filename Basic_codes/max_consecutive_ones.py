
def findMaxConsecutiveOnes(nums):
    count = 0
    max_count = 0

    for num in nums:
        if num == 1:
            count += 1
        else:
            count = 0

        max_count = max(max_count, count)

    return max_count


def main():
    nums = [1, 1, 0, 1, 1, 1]

    result = findMaxConsecutiveOnes(nums)

    print("Maximum Consecutive Ones:", result)


if __name__ == "__main__":
    main()
