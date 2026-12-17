class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        nums = '2','3','4','5','6','7','8','9'
        alp = 'abc','def','ghi','jkl','mno','pqrs','tuv','wxyz'
        d ={}
        res=[]
        for i in range(8):
            d[nums[i]] = alp[i]
        def matchalp(i, n):
            if len(n) == len(digits):
                res.append(n)
                return
            for ch in (d[digits[i]]):
                matchalp(i+1,n+ch)
        if digits:
            matchalp(0,'')
        return res
        #     empstr = []
        #     res = []
        #     for ch in n:
        #         empstr.append(d[ch])
        #     for i in empstr[0]:
        #         for j in empstr[1]:
        #             res.append(i+j)
        #     return res
        # return matchalp(digits)