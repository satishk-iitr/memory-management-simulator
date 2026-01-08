# Memory Management Simulator

## Overview
This project simulates how an Operating System manages memory.  
It models:
- Dynamic memory allocation
- Fragmentation handling
- Multilevel CPU cache behavior
- Virtual memory using paging

The goal is to simulate OS-level memory management concepts using user-space Python code, not to build a real OS kernel.





## Demo Video

https://drive.google.com/file/d/1PLDYVr7Rq2Pj61-uGwGNU3yIQBVubzg7/view?usp=sharing



## Features Implemented

### 1. Physical Memory Simulation
- Contiguous physical memory of configurable size
- Dynamic memory block splitting and merging

### 2. Memory Allocation Strategies
- First Fit
- Best Fit
- Worst Fit
- Coalescing of adjacent free blocks

### 3. Metrics and Statistics
- Memory utilization
- Internal fragmentation
- External fragmentation
- Allocation success rate

### 4. Multilevel Cache Simulation
- L1 and L2 cache
- Configurable cache size, block size, and associativity
- FIFO and LRU replacement policies
- Cache hit/miss tracking
- Miss penalty propagation

### 5. Virtual Memory Simulation (Optional Extension)
- Paging-based virtual memory
- Page table for address translation
- Page faults and page hits
- FIFO / LRU page replacement
- Integration with cache hierarchy

---

## Command Line Interface

Supported commands:
init memory <size>
set allocator <first|best|worst>
malloc <size>
free <block_id>
dump
access <hex_address>
stats
exit

---

## Project Structure

memory-management-simulator/
├── main.py
├── allocator.py
├── cache.py
├── virtual_memory.py
├── stats.py
├── workloads/
│ ├── workload1.txt
│ └── workload2.txt
├── docs/
│ └── design_doc.md
├── README.md
└── .gitignore

---

## How to Run

1. Ensure Python 3 is installed
2. Navigate to the project directory
3. Run: python main.py




## Notes

Virtual memory and cache simulation are logically separated from heap allocation.
Sample input workloads are provided in the workloads/ directory.
Some simplifications are intentional to keep the simulator focused on conceptual correctness.