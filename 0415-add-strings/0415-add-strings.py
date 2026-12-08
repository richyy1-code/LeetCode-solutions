class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        carry = 0
        result = []
        i = len(num1)-1
        j = len(num2)-1
        while i >= 0 or j >= 0 or carry:
            digit1 = int(num1[i]) if i >= 0 else 0
            digit2 = int(num2[j]) if j >= 0 else 0
            current_sum = digit1+digit2+carry
            result.append(str(current_sum%10))
            carry = current_sum//10
            i-=1
            j-=1
        result = result[::-1]
        return ''.join(result)


             
        


        