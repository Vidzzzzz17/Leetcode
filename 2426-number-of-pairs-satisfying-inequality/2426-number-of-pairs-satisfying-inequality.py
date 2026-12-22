
class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], diff: int) -> int:
        n = len(nums1)

        # Transform the inequality
        arr = [a - b for a, b in zip(nums1, nums2)]

        def merge_sort(left, right):
            if right - left <= 1:
                return 0

            mid = (left + right) // 2

            count = merge_sort(left, mid)
            count += merge_sort(mid, right)

            # Count valid pairs across both halves
            j = mid

            for i in range(left, mid):
                while j < right and arr[i] > arr[j] + diff:
                    j += 1

                count += right - j

            # Merge sorted halves
            merged = []
            i, j = left, mid

            while i < mid and j < right:
                if arr[i] <= arr[j]:
                    merged.append(arr[i])
                    i += 1
                else:
                    merged.append(arr[j])
                    j += 1

            merged.extend(arr[i:mid])
            merged.extend(arr[j:right])

            arr[left:right] = merged

            return count

        return merge_sort(0, n)
