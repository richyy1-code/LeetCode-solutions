class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        answer = []
        rules = [(3,"Fizz"), (5,"Buzz")]
        for i in range(1,n+1):
            temp = ""
            for divisor, word in rules:
                if i%divisor==0:
                    temp+=word
            answer.append(temp or str(i))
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
        