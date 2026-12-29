class Solution:
    def reverseWords(self, s:str) -> str:
        words = s.split()
        print(words)
        words.reverse()
        return " ".join(words)


if __name__ == "__main__":
    sol = Solution()
    s = input()
    print(sol.reverseWords(s))