# Memory Management Simulator - Design Document

## Overview

This project simulates OS memory management behavior. It covers physical memory allocation/deallocation, multilevel CPU cache, and virtual memory with paging. Everything runs in user-space Python - we're modeling OS concepts, not building an actual kernel.

## Assumptions

- Physical memory = contiguous fixed-size block
- Dynamic allocation uses block splitting and coalescing
- Virtual memory via paging (optional extension)
- No buddy allocation (optional feature, not implemented)
- Cache simulation = read-only (no write policies)

## Physical Memory Layout

Memory is a linked list of blocks. Each block has:
- Start address
- Size
- Status (free/used)
- Block ID (if allocated)

When allocating: split free blocks as needed
When freeing: merge adjacent free blocks to reduce fragmentation

## Allocation Strategies

Three algorithms implemented:
- First Fit
- Best Fit  
- Worst Fit

Allocation flow:
1. Find suitable free block per strategy
2. Split if oversized
3. Assign unique block ID

Deallocation flow:
1. Free the block
2. Coalesce adjacent free blocks

## Statistics

Tracked metrics:
- Total physical memory
- Used memory
- Memory utilization %
- Internal fragmentation
- External fragmentation
- Allocation success/failure rate
- Cache hits/misses per level

## Cache Hierarchy

Two-level cache:
- L1 Cache
- L2 Cache

Per-level configuration:
- Cache size
- Block size
- Set-associative organization
- Associativity (ways)
- Replacement policy (FIFO or LRU)

Access flow:
1. Check L1
2. L1 miss → check L2
3. L2 miss → main memory

Stats include hits, misses, hit ratios, and miss penalties.

## Command Line Interface

Available commands:
```
init memory <size>
set allocator <first | best | worst>
malloc <size>
free <block_id>
dump
access <hex_virtual_address>
stats
```

## Limitations

- No cache write policies
- Fragmentation metrics are approximate

## Virtual Memory (Optional Extension)

Paging-based virtual memory integrated with cache hierarchy.

### Address Translation

Page size: 256 bytes

Given virtual address:
- VPN = virtual_address / page_size
- Offset = virtual_address % page_size

Translation path:
```
Virtual Address → Page Table → Physical Address → Cache → Memory
```

Physical address formula:
```
physical_address = (frame_number × page_size) + offset
```

### Page Table

Hash map implementation storing:
- Virtual Page Number (VPN)
- Physical frame number

Valid entry = page resident in physical memory

### Page Faults

Page hit: VPN exists in page table
Page fault: VPN not in page table

Fault handling:
1. Allocate free frame if available
2. If none free, evict victim page
3. Load new page
4. Update page table

### Replacement Policies

Supported policies:
- FIFO (First-In, First-Out)
- LRU (Least Recently Used)

LRU tracks access recency for better real-world behavior.

### Cache Integration

After address translation, physical address goes through:
1. L1 Cache
2. L2 Cache  
3. Main Memory

Clear separation between VM translation and cache operations.

