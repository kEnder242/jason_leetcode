from solution import Solution

def test_basic():
    sol = Solution()
    assert sol.containsDuplicate([1, 2, 3, 1]) == True
    assert sol.containsDuplicate([1, 2, 3, 4]) == False

def test_telemetry_burst():
    """Simulates a burst of PCIe error IDs where 0xDEAD is repeating."""
    sol = Solution()
    pcie_errors = [0xDEAD, 0xBEEF, 0xCAFE, 0xDEAD]
    assert sol.containsDuplicate(pcie_errors) == True

if __name__ == "__main__":
    test_basic()
    test_telemetry_burst()
    print("All validation tests passed!")
