class Solution:
    def getSum(self, a: int, b: int) -> int:

        MASK = 0xFFFFFFFF
        MASK_UNSIGNED = 0x7FFFFFFF

        a &= MASK
        b &= MASK 

        while b!=0:
            carry = (a & b) << 1 & MASK
            a = a ^ b & MASK
            b = carry 
        
        if a <= MASK_UNSIGNED:
            return a 
        return ~(a ^ MASK)