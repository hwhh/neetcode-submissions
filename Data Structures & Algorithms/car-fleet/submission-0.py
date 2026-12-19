import math

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        vals = sorted(zip(position, speed), reverse=True)

        groups = 0
        max_step = 0

        for pos, spd in vals:
            step = (target - pos) / spd

            if step > max_step:
                groups += 1
                max_step = step
 
        return groups
            
           




