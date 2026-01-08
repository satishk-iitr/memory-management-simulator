# allocator.py

class Block:
    def __init__(self, start, size, free=True, bid=None):
        self.start = start
        self.size = size
        self.free = free
        self.bid = bid
        self.next = None


class MemoryAllocator:
    def __init__(self, size):
        self.size = size
        self.head = Block(0, size)
        self.counter = 0
        self.strategy = "first"

        # stats
        self.alloc_success = 0
        self.alloc_fail = 0

    def set_strategy(self, strategy):
        if strategy in ["first", "best", "worst"]:
            self.strategy = strategy

    # -------- BLOCK SELECTION --------
    def _find_block(self, req_size):
        curr = self.head
        candidates = []

        while curr:
            if curr.free and curr.size >= req_size:
                candidates.append(curr)
            curr = curr.next

        if not candidates:
            return None

        if self.strategy == "first":
            return candidates[0]

        if self.strategy == "best":
            return min(candidates, key=lambda b: b.size)

        if self.strategy == "worst":
            return max(candidates, key=lambda b: b.size)

    # -------- MALLOC --------
    def malloc(self, req_size):
        block = self._find_block(req_size)

        if not block:
            self.alloc_fail += 1
            return None, None

        self.alloc_success += 1
        self.counter += 1

        if block.size > req_size:
            new_block = Block(
                block.start + req_size,
                block.size - req_size
            )
            new_block.next = block.next
            block.next = new_block

        block.size = req_size
        block.free = False
        block.bid = self.counter

        return block.bid, block.start

    # -------- FREE --------
    def free(self, bid):
        curr = self.head

        while curr:
            if curr.bid == bid:
                curr.free = True
                curr.bid = None

                # coalesce with next
                if curr.next and curr.next.free:
                    curr.size += curr.next.size
                    curr.next = curr.next.next

                return True

            curr = curr.next

        return False

    # -------- MEMORY DUMP --------
    def dump(self):
        out = []
        curr = self.head

        while curr:
            status = "FREE" if curr.free else f"USED (id={curr.bid})"
            out.append(
                f"[0x{curr.start:04X} - 0x{curr.start + curr.size - 1:04X}] {status}"
            )
            curr = curr.next

        return out

    # -------- METRICS HELPERS --------
    def used_memory(self):
        used = 0
        curr = self.head
        while curr:
            if not curr.free:
                used += curr.size
            curr = curr.next
        return used

    def free_blocks(self):
        blocks = []
        curr = self.head
        while curr:
            if curr.free:
                blocks.append(curr.size)
            curr = curr.next
        return blocks
