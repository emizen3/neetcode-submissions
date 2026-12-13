class Solution:
    def isHappy(self, n: int) -> bool:
        
        def SoS(num):
            arr = []
            num = str(num)
            for n in num:
                num = int(n)
                arr.append(num)
            total = 0
            for num in arr:
                num = num**2
                total += num
            return total
        
        s = set()
        while SoS(n) != 1:
            if SoS(n) in s:
                return False
            s.add(SoS(n))
            n = SoS(n)
        return True
