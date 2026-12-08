"""Lesson 15.1 worked problems: merge sort."""
from dsa.u11_linked_lists import ListNode, from_list, merge_sorted, to_list
from dsa.u15_sorting import merge_sort
from dsa.worked import lc


def sort_array(nums: list[int]) -> list[int]:
    return merge_sort(nums)


lc(912, brute=lambda nums: sorted(nums), gen=lambda rng: {"nums": [rng.randint(-9, 9) for _ in range(rng.randint(1, 15))]})(sort_array)


# --8<-- [start:lc88]
def merge_into(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    write = m + n - 1                 # fill nums1 from the back, where the free space is
    i, j = m - 1, n - 1               # last real item of each list
    while j >= 0:                     # once nums2 is used up, the rest of nums1 is already in place
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[write] = nums1[i]
            i -= 1
        else:
            nums1[write] = nums2[j]
            j -= 1
        write -= 1
# --8<-- [end:lc88]


def _merge_into_brute(nums1, m, nums2, n):
    nums1[:] = sorted(nums1[:m] + nums2)


def _gen_merge_into(rng):
    m, n = rng.randint(0, 6), rng.randint(0, 6)
    a = sorted(rng.randint(-9, 9) for _ in range(m))
    b = sorted(rng.randint(-9, 9) for _ in range(n))
    return {"nums1": a + [0] * n, "m": m, "nums2": b, "n": n}


lc(88, result="arg:nums1", brute=_merge_into_brute, gen=_gen_merge_into)(merge_into)


# --8<-- [start:lc148]
def sort_list(head: ListNode | None) -> ListNode | None:
    if head is None or head.next is None:
        return head                         # 0 or 1 node: already sorted
    slow, fast = head, head.next            # find the end of the first half
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    second, slow.next = slow.next, None     # cut the list in two
    return merge_sorted(sort_list(head), sort_list(second))   # lesson 11.2's merge
# --8<-- [end:lc148]


lc(148, args={"head": "list_node"}, result="list_node", brute=lambda head: from_list(sorted(to_list(head))),
   gen=lambda rng: {"head": [rng.randint(-9, 9) for _ in range(rng.randint(0, 12))]})(sort_list)


# --8<-- [start:lc315]
def count_smaller(nums: list[int]) -> list[int]:
    counts = [0] * len(nums)

    def sort(items):                        # items: (value, original index), returned sorted by value
        if len(items) <= 1:
            return items
        mid = len(items) // 2
        left, right = sort(items[:mid]), sort(items[mid:])
        merged, j = [], 0
        for value, index in left:
            while j < len(right) and right[j][0] < value:
                merged.append(right[j])     # a smaller item from the right half goes first...
                j += 1
            counts[index] += j              # ...and every one taken so far was after this item and smaller
            merged.append((value, index))
        merged.extend(right[j:])
        return merged

    sort(list(zip(nums, range(len(nums)))))
    return counts
# --8<-- [end:lc315]


lc(315, brute=lambda nums: [sum(nums[j] < x for j in range(i + 1, len(nums))) for i, x in enumerate(nums)],
   gen=lambda rng: {"nums": [rng.randint(-5, 5) for _ in range(rng.randint(1, 12))]})(count_smaller)
