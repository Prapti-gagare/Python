
class Solution:
    def isPalindrome(self, x):
        num = str(x)
        return num == num[::-1]


def main():
    x = int(input("Enter a number: "))
    obj = Solution()
    result = obj.isPalindrome(x)
    print(result)


if __name__ == "__main__":
    main()

