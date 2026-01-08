# virtual_memory.py
from collections import deque, OrderedDict

class PageTableEntry:
    def __init__(self, frame):
        self.frame = frame


class VirtualMemory:
    def __init__(self, page_size=256, num_frames=8, policy="fifo"):
        self.page_size = page_size
        self.num_frames = num_frames
        self.policy = policy

        self.page_table = {}          # VPN -> PageTableEntry
        self.free_frames = deque(range(num_frames))

        # replacement tracking
        if policy == "lru":
            self.order = OrderedDict()   # VPN order
        else:
            self.order = deque()         # FIFO

        # stats
        self.page_hits = 0
        self.page_faults = 0

    def translate(self, virtual_address):
        vpn = virtual_address // self.page_size
        offset = virtual_address % self.page_size

        # PAGE HIT
        if vpn in self.page_table:
            self.page_hits += 1
            if self.policy == "lru":
                self.order.move_to_end(vpn)
            frame = self.page_table[vpn].frame
            return frame * self.page_size + offset, False

        # PAGE FAULT
        self.page_faults += 1

        # get frame
        if self.free_frames:
            frame = self.free_frames.popleft()
        else:
            # eviction
            if self.policy == "lru":
                evict_vpn, _ = self.order.popitem(last=False)
            else:
                evict_vpn = self.order.popleft()

            frame = self.page_table[evict_vpn].frame
            del self.page_table[evict_vpn]

        # map new page
        self.page_table[vpn] = PageTableEntry(frame)

        if self.policy == "lru":
            self.order[vpn] = None
        else:
            self.order.append(vpn)

        return frame * self.page_size + offset, True
