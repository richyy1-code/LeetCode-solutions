class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r = 0, len(height)-1
        best = 0
        while l<r:
            w = r-l
            h = min(height[l], height[r])
            v = h*w
            if v > best: best = v
            if height[l] < height[r]:
                l+=1
            else:
                r-=1
        return best

        # v_list = []
        # for i in range(len(height)):
        #     d = 1
        #     for j in range(i, len(height)-1):
        #         l1 = height[i]
        #         l2 = height[j+1]
        #         if l1 <= l2:
        #             v = l1 * d
        #             v_list.append(v)
        #             d += 1                   
        #         else:
        #             v= l2 *d
        #             d += 1
        #             v_list.append(v)
        # return max(v_list)
        
            
        

        