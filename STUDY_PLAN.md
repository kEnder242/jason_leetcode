# 🏔️ NVIDIA Senior Platform Telemetry: The Master Study plan
**Candidate:** Jason Allred | **Target Date:** Feb 2 & 4, 2026
**Current Location:** Seoul, SK (Transit to PDX) | **Lab:** Z87 Pinky Node

---

## 📂 Section 0: The Guided Tour (Top 10 Warmup)
*These problems focus on how data is buffered, deduplicated, and analyzed in real-time.*

| Priority | Category | Problem (LeetCode 75/Blind 75) | Nvidia Telemetry Use-Case |
| :--- | :--- | :--- | :--- |
| **1** | Arrays | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Filtering redundant PCIe error bursts at the agent level. |
| **2** | Heap | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Identifying the "Top 5" GPUs hitting thermal limits. |
| **3** | Intervals | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Collapsing overlapping alert windows from a noisy sensor. |
| **4** | Slide Window | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Detecting peak power spikes in a rolling 60-second window. |
| **5** | Arrays | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Calculating relative health scores without division overhead. |
| **6** | Stack | [Min Stack](https://leetcode.com/problems/min-stack/) | Tracking historical low-water marks for voltage/current. |
| **7** | Two Pointers | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Optimizing data buffering windows. |
| **8** | Strings | [Longest Substring...](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | High-speed log parsing and unique event detection. |
| **9** | Intervals | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Scheduling non-conflicting telemetry capture windows. |
| **10** | Heap | [Kth Largest Element...](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Real-time p99 latency calculation. |

---

## 📑 Section 1: Context & Resources
### **Critical Links**
- **Resume:** [Latest Text Resume (Google Drive)](https://drive.google.com/file/d/1a-w-AWr6CflU2_MQepLmTlGne8h7zlv6/view?usp=sharing)
- **Job Req:** [Nvidia JR2002276 Senior Platform Telemetry](https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite/job/Senior-Platform-Telemetry-Engineer_JR2002276)
- **Project Context:** [HomeLabAI_dev](/home/jallred/HomeLabAI_dev) | [Portfolio_Dev](/home/jallred/Portfolio_Dev)

### **The "Bicameral" Lab Infrastructure**
- **Node "Brain" (4090):** WSL2/Windows. High-reasoning node.
- **Node "Pinky" (Z87 Linux):** The Telemetry Target. Native hardware for low-level MSR/RAPL access.
- **Stack:** Prometheus (Pull), InfluxDB (Push), Grafana (Visualization).

---

## 🛠️ Section 2: Technical Deep-Dives (JR2002276 Alignment)
*Focus on these three pillars derived from the job description.*

### **Pillar 1: Fleet Management & Redfish**
- **Goal:** Understand "Out-of-Band" (OOB) vs "In-Band" telemetry.
- **Lab Task:** Use Gemini CLI to simulate a Redfish JSON payload for your 2080 Ti node.
- **Talking Point:** "I manage a distributed lab where I simulate OOB telemetry using Redfish-like payloads to validate my Grafana dashboards."

### **Pillar 2: High-Cardinality & Scaling (InfluxDB focus)**
- **Goal:** Explain how to handle 10,000 nodes without exploding the database.
- **Action:** Discuss why adding a `timestamp` or `user_id` as a **tag** is a disaster for InfluxDB memory.
- **Talking Point:** "In my Z87 lab, I stress-tested my InfluxDB ingestion by artificially inflating label cardinality."

### **Pillar 3: The "Agent Tax" (Performance Optimization)**
- **Goal:** Show you can write telemetry agents that don't steal cycles from the AI workload.
- **Talking Point:** "My HomeLabAI work (84% VRAM reduction via fused kernels) shows my commitment to low-overhead platform software."

---

## 📅 Section 3: The Final Countdown (Logistics)
- **Jan 28-30 (Seoul):** Focus on the **Top 10 LeetCode Tour**. Use Gemini CLI for code reviews.
- **Jan 30 (Transit):** Review System Design notes on high-frequency data pipelines.
- **Feb 1 (Portland):** Final Z87 Lab check. Ensure the **RAPL Shim** is visible in Grafana.
- **Feb 2 & 4:** Interview Days.

