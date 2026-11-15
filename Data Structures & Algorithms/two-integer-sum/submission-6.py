class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    # input:
    #     array of integers
    #     integer target
    # output:
    #     two indices (not values)
    # condition:
    #     values add up to target
    #     i is not equal to j
    #         cannot use the same element twice
    # "exactly one pair"
    #     never have to handle no answer case
    #     never choose between multiple answers
    # smaller index first
    

    # at index i
    #     check index i + 1 all the way to n-1
    #     compare
    #     if adding them equals traget
    #     return index i index j

        # for i in range(len(nums)):
        #     for j in range(i, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]
    # complexity is o(n^2)
    # we need to make it so we dont have a nested loop


        values = {}
        
        for i, n in enumerate(nums):
            diff = target - n
            if diff in values:
                return [values[diff], i]
            values[n] = i