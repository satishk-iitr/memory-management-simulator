# main.py

from allocator import MemoryAllocator
from cache import CacheLevel
from stats import print_stats
from virtual_memory import VirtualMemory

allocator = None

# cache setup
L1 = CacheLevel("L1", 64, 16, 2, 1, policy="lru")
L2 = CacheLevel("L2", 256, 16, 4, 5, policy="lru")

# virtual memory
vm = VirtualMemory(page_size=256, num_frames=8, policy="lru")

print("Memory Management Simulator")

while True:
    cmd = input("> ").split()
    if not cmd:
        continue

    if cmd[0] == "init":
        allocator = MemoryAllocator(int(cmd[2]))
        print("Memory initialized")

    elif cmd[0] == "set":
        allocator.set_strategy(cmd[2])
        print("Allocator set")

    elif cmd[0] == "malloc":
        bid, addr = allocator.malloc(int(cmd[1]))
        if bid:
            print(f"Allocated block id={bid} at address=0x{addr:04X}")
        else:
            print("Allocation failed")

    elif cmd[0] == "free":
        if allocator.free(int(cmd[1])):
            print("Block freed")
        else:
            print("Invalid block id")

    elif cmd[0] == "dump":
        for line in allocator.dump():
            print(line)

    elif cmd[0] == "access":
        vaddr = int(cmd[1], 16)

        paddr, fault = vm.translate(vaddr)
        if fault:
            print("PAGE FAULT")

        hit1, t1 = L1.access(paddr)
        if hit1:
            print("L1 HIT | Time:", t1)
        else:
            hit2, t2 = L2.access(paddr)
            if hit2:
                print("L1 MISS → L2 HIT | Time:", t1 + t2)
            else:
                print("L1 MISS → L2 MISS → MEMORY | Time:", t1 + t2 + 50)

    elif cmd[0] == "stats":
        print_stats(allocator, L1, L2, vm)

    elif cmd[0] == "exit":
        break

    else:
        print("Unknown command")
