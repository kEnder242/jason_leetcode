# 📓 Telemetry Algorithm Study Notes

**Candidate:** Jason Allred
**Focus:** NVIDIA Senior Platform Telemetry (JR2002276)

---

## 01. Contains Duplicate (Arrays)
**Date:** Jan 27, 2026
**Telemetry Use-Case:** Filtering redundant PCIe error bursts (e.g., repeating `0xDEAD` signals) to prevent log flooding.

### Key Insights
*   **Hash Set vs. Brute Force:**
    *   Using a `set` gives $O(1)$ lookups, bringing total complexity to $O(N)$.
    *   Brute force would be $O(N^2)$ — unacceptable for high-frequency telemetry agents.
*   **Engineering Philosophy (Readability > Golfing):**
    *   While `len(nums) != len(set(nums))` is clever, an explicit `for` loop is superior for production.
    *   **Why?** It allows for future instrumentation (logging specific error IDs, breaking early) and is easier to debug during an incident.

### Code Snippet (Python)
```python
seen = set()
for num in nums:
    if num in seen:
        return True
    seen.add(num)
return False
```
