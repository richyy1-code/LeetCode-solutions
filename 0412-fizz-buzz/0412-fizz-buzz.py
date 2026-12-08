class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        answer = []
        pairs = [[3,"Fizz"], [5,"Buzz"]]
        for i in range(1,n+1):
            temp = ""
            j=0
            while j<len(pairs):
                if i%pairs[j][0]==0:
                    temp+=pairs[j][1]
                j+=1
            if not temp:
                temp = str(i)
            answer.append(temp)
        return answer


        # answer = []
        # for i in range(1,n+1):
        #     temp = ""
        #     if i%3==0:
        #         temp+="Fizz"
        #     if i%5==0:
        #         temp+="Buzz"
        #     if not temp:
        #         temp = str(i)
        #     answer.append(temp)
        # return answer

        # answer = []
        # for i in range(1,n+1):
        #     if i%3==0:
        #         answer.append("FizzBuzz" if i%5==0 else "Fizz")
        #     else:
        #         answer.append("Buzz" if i%5==0 else str(i))
        # return answer
        