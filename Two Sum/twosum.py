import random

# nums = [2,7,11,15]
# target = 9


# def twoSum(nums, target):
#     # loop through the array and sum each number
#     # if the sum of the numbers is equal to the target then render the index of the numbers
#     i = -1
#     for num in nums:
#         num1 = nums[i]
#         num2 = nums[i+1]
#         sum = num1 + num2
#         i +=1
#         if sum == target:
#             print(nums.index(num1), nums.index(num2))

# twoSum(nums, 9)

# class Solution(object):
    
#     def __init__(self, nums, target):
#         self.nums = nums
#         self.target = target
#     def twoSum(self, nums):
#         i = 0
#         for self.num in self.nums:
#             i += 1
            
            
# my_numbers = Solution(nums, 9)
# my_numbers.twoSum(nums)

# class Vehicle(object):
#     def __init__(self, carName):
#         self.carName = carName
        
#     def move_vehicle(self):
#         print(f'{self.carName} andou')
        
# carro = Vehicle("Onix")
# carro.move_vehicle()
        
nums = [3,3]
target = 6

class Solution(object):
    def __init__(self, nums, target):
        self.nums = nums
        self.target = target

    def twoSum(self):
        # loop through the array and sum each number
        # if the sum of the numbers is equal to the target then render the index of the numbers
        i = -1
        for num in nums:
            num1 = nums[i]
            num2 = nums[i+1]
            sum = num1 + num2
            i +=1
            if sum == target:
                print(nums.index(num1), nums.index(num2))

my_solution = Solution(nums, 9)
my_solution.twoSum()