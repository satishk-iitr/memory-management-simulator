# cache.py
import math
from collections import deque, OrderedDict


class CacheSet:
    def __init__(self, ways, policy="fifo"):
        self.ways = ways
        self.policy = policy

        if policy == "lru":
            self.lines = OrderedDict()   # tag -> None
        else:
            self.lines = deque()         # FIFO queue

    def access(self, tag):
        # -------- LRU --------
        if self.policy == "lru":
            if tag in self.lines:
                # HIT: move to most recently used
                self.lines.move_to_end(tag)
                return True

            # MISS
            if len(self.lines) >= self.ways:
                # evict least recently used
                self.lines.popitem(last=False)

            self.lines[tag] = None
            return False

        # -------- FIFO --------
        else:
            for t in self.lines:
                if t == tag:
                    return True

            if len(self.lines) >= self.ways:
                self.lines.popleft()

            self.lines.append(tag)
            return False


class CacheLevel:
    def __init__(self, name, size, block_size, associativity,
                 latency, policy="fifo"):
        self.name = name
        self.size = size
        self.block_size = block_size
        self.associativity = associativity
        self.latency = latency
        self.policy = policy

        self.num_blocks = size // block_size
        self.num_sets = self.num_blocks // associativity

        self.offset_bits = int(math.log2(block_size))
        self.index_bits = int(math.log2(self.num_sets))

        self.sets = [
            CacheSet(associativity, policy)
            for _ in range(self.num_sets)
        ]

        self.hits = 0
        self.misses = 0

    def access(self, address):
        index = (address >> self.offset_bits) & (self.num_sets - 1)
        tag = address >> (self.offset_bits + self.index_bits)

        cache_set = self.sets[index]
        hit = cache_set.access(tag)

        if hit:
            self.hits += 1
        else:
            self.misses += 1

        return hit, self.latency
