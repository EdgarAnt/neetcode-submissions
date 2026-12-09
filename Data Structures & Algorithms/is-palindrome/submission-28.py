class Solution:
    def isPalindrome(self, s: str) -> bool:
            ss=s.lower()
            l=0
            r=len(ss)-1
            while l<r:
                if l<r and not ss[l].isalnum():
                    l+=1
                elif l<r and not ss[r].isalnum():
                    r-=1    
                elif ss[l] != ss[r]:
                    return False
                else:
                    l+=1
                    r-=1
            return True


            