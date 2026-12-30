
class Solution(object):
    def findErrorNums(self, nums):
        seen = set()
        duplicate = 0

        for num in nums:
            if num in seen:
                duplicate = num
            else:
                seen.add(num)

        for i in range(1, len(nums) + 1):
            if i not in seen:
                missing = i

        return [duplicate, missing]


def main():
    nums = [1, 2, 2, 4]

    obj = Solution()
    result = obj.findErrorNums(nums)

    print(result)


if __name__ == "__main__":
    main()
