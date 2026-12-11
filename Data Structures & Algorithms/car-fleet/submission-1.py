class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [(position, speed) for position, speed in zip(position, speed)]
        fleets = currTime = 0
        cars.sort(reverse=True)
        for car in cars:
            position, speed = car
            distanceTime = (target-position) / speed
            if currTime < distanceTime:
                fleets += 1
                currTime = distanceTime
        
        return fleets