class Solution:
    def reverse(self, x: int) -> int:
        rev = ""
        neg = False
        if x < 0:
            x *=-1
            neg = True
        while x > 0:
            rev += str(x%10)
            x//=10
        res = 0
        for char in rev:
            if (res*10) + int(char) <= 2**31:
                res = (res*10) + int(char)
            else:
                return 0
        if neg:
            return -1 * res 
        return res 
            
        

        