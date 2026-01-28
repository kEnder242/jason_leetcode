class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """
        Scenario: Filtering redundant PCIe error bursts.
        If a specific error ID (integer) appears more than once in the 
        current buffer, we return True to trigger a deduplication logic.
        """
        # use set to fill buckets - assuming 'in' is fast we have O(n)
        seen = set()
        for number in nums:
            if number in seen:
                return True
            seen.add(number)        
        return False


if __name__ == "__main__":
    # Quick manual check
    sol = Solution()
    print(f"Test 1 (Duplicate): {sol.containsDuplicate([1, 2, 3, 1])}")
    print(f"Test 2 (Unique): {sol.containsDuplicate([1, 2, 3, 4])}")
