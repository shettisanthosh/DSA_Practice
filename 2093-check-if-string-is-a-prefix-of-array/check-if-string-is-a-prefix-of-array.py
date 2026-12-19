class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        st=""
        for word in words:
            st+=word
            if st==s:
                return True
        return False