class Solution:
    def reverseBits(self, n: int) -> int:
        # bits = [0] * 32
        # pos = -1
        # while n > 0:
        #     bits[pos] = n%2
        #     n //= 2
        #     pos -= 1
        # number = 0
        # for i, bit in enumerate(bits):
        #     number += (bit * (2**i))
        # return number

        result = 0
        for _ in range(32):
            result = (result<<1)|(n&1)
            n>>=1
        return result

            




        