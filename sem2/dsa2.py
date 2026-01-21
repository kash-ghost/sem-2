class Solution:
    def reverse(self, x: int) -> int:
        rev_number=0
        while(x>0):
                remainder=x%10
                rev_num=(rev_num*10)+remainder
                x=x//10   
        return reversed_number