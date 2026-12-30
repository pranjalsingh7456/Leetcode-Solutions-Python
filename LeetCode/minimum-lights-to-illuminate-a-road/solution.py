class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * n

        # Step 1: Mark existing bulb ranges
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1

                if right + 1 < n:
                    diff[right + 1] -= 1

        # Step 2: Find dark continuous segments
        coverage = 0
        count = 0
        ans = 0

        for x in diff:
            coverage += x

            if coverage == 0:
                count += 1
            else:
                ans += (count + 2) // 3
                count = 0

        # Remaining dark segment
        ans += (count + 2) // 3

        return ans