class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        # pairs = {'0':0,'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9}
        # f_num = 0
        # for char in num1:
        #     f_num = (f_num * 10) + pairs[char]
        # s_num = 0
        # for char in num2:
        #     s_num = (s_num * 10) + pairs[char]
        # return str(f_num + s_num)

        carry = 0
        answer = ""
        while num1 or num2 or carry:
            digit1 = num1[-1] if num1 else 0
            digit2 = num2[-1] if num2 else 0
            current_sum = int(digit1)+int(digit2)+carry
            answer += str(current_sum%10)
            carry = 1 if current_sum >= 10 else 0
            num1 = num1[:-1]
            num2 = num2[:-1]
        return answer[::-1]


             
        


        