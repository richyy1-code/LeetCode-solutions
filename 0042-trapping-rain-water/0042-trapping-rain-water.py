class Solution:
    def trap(self, height: list[int]) -> int:
        total = 0
        l = 0
        r = len(height)-1
        max_l = height[l]
        max_r = height[r]
        while l<r:
            max_l = height[l] if height[l]>max_l else max_l
            max_r = height[r] if height[r]>max_r else max_r
            if max_l < max_r:
                total += max_l - height[l]
                l+=1
            else:
                total += max_r - height[r]
                r-=1
        return total

        # total = 0
        # max_left = []
        # s_left = 0
        # for i in range(len(height)):
        #     s_left = max(s_left, height[i])
        #     max_left.append(s_left)

        # max_right = [0]*len(height)
        # s_right = 0
        # for i in range(len(height)-1, -1, -1):
        #     s_right = max(s_right, height[i])
        #     max_right[i] = s_right
        # for i in range(len(height)):
        #     total += min(max_left[i], max_right[i])-height[i]
        # return total    


        # total = 0
        # i=1
        # while i < len(height)-1:
        #     l,l_h=i, height[i]
        #     r,r_h=i, height[i]
        #     while l >= 0 or r < len(height):
        #         if l >= 0:
        #             if height[l] > l_h:
        #                 l_h = height[l]
        #             l-=1
        #         if r < len(height):
        #             if height[r] > r_h:
        #                 r_h = height[r]
        #             r+=1
                
        #     total += min(l_h, r_h)-height[i]
        #     i += 1
        # return total

                










        