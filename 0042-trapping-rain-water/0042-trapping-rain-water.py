class Solution:
    def trap(self, height: list[int]) -> int:
        total = 0
        max_left = [0]
        s_left = height[0]
        i = 1
        while i < len(height):
            s_left = max(s_left, height[i])
            max_left.append(s_left)
            i+=1
        max_right = [0]
        s_right = height[-1]
        i = len(height)-2
        while i>=0:
            s_right = max(s_right, height[i])
            max_right.append(s_right)
            i-=1
        l, r = 0, len(height)-1
        while l<r:
            max_right[l], max_right[r] = max_right[r], max_right[l]
            l+=1
            r-=1
        i = 1
        while i < len(height)-1:
            total += min(max_left[i], max_right[i])-height[i]
            i += 1
        return total


            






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

                










        