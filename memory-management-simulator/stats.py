# stats.py

def print_stats(allocator, L1, L2, vm):
    total = allocator.size
    used = allocator.used_memory()
    free_blocks = allocator.free_blocks()

    free_total = sum(free_blocks)
    largest_free = max(free_blocks) if free_blocks else 0

    # Memory utilization
    utilization = (used / total) * 100 if total else 0

    # External fragmentation
    if free_total > 0:
        external_frag = 1 - (largest_free / free_total)
    else:
        external_frag = 0

    # Internal fragmentation (small leftover fragments)
    internal_frag = sum(b for b in free_blocks if b < 16)

    # Allocation success / failure
    total_allocs = allocator.alloc_success + allocator.alloc_fail
    success_rate = (
        allocator.alloc_success / total_allocs
        if total_allocs > 0 else 0
    )

    print(f"Total memory: {total}")
    print(f"Used memory: {used}")
    print(f"Memory utilization: {utilization:.2f}%")
    print(f"Internal fragmentation: {internal_frag}")
    print(f"External fragmentation: {external_frag:.2f}")
    print(f"Allocation success rate: {success_rate:.2f}")

    print(f"L1 hits/misses: {L1.hits} {L1.misses}")
    print(f"L2 hits/misses: {L2.hits} {L2.misses}")

    print(f"Page hits: {vm.page_hits}")
    print(f"Page faults: {vm.page_faults}")
