# Find Center of Star Graph

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python |
| **Solved On** | December 31, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/find-center-of-star-graph/) |
| **Runtime** | 0 ms |
| **Memory** | 33.2 MB |

## Problem Description

<p>There is an undirected <strong>star</strong> graph consisting of <code>n</code> nodes labeled from <code>1</code> to <code>n</code>. A star graph is a graph where there is one <strong>center</strong> node and <strong>exactly</strong> <code>n - 1</code> edges that connect the center node with every other node.</p>

<p>You are given a 2D integer array <code>edges</code> where each <code>edges[i] = [u<sub>i</sub>, v<sub>i</sub>]</code> indicates that there is an edge between the nodes <code>u<sub>i</sub></code> and <code>v<sub>i</sub></code>. Return the center of the given star graph.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python</button></span></span><strong class="example">Example 1:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/02/24/star_graph.png" style="width: 331px; height: 321px;">
<pre><strong>Input:</strong> edges = [[1,2],[2,3],[4,2]]
<strong>Output:</strong> 2
<strong>Explanation:</strong> As shown in the figure above, node 2 is connected to every other node, so 2 is the center.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> edges = [[1,2],[5,1],[1,3],[1,4]]
<strong>Output:</strong> 1
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>3 &lt;= n &lt;= 10<sup>5</sup></code></li>
	<li><code>edges.length == n - 1</code></li>
	<li><code>edges[i].length == 2</code></li>
	<li><code>1 &lt;= u<sub>i,</sub> v<sub>i</sub> &lt;= n</code></li>
	<li><code>u<sub>i</sub> != v<sub>i</sub></code></li>
	<li>The given <code>edges</code> represent a valid star graph.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: 🚀 Easy Solution in [ALL LANUAGES] to Find the Center of a Star Graph 🌟 (Beats 100%)
**Author**: [@santhosh_kumar_13](https://leetcode.com/santhosh_kumar_13/)
**Upvotes**: 26 👍
**Link**: [View Original Post](https://leetcode.com/problems/find-center-of-star-graph/solutions/5374953/)

---

Hi LeetCoders! \uD83C\uDF1F Today, I\u2019m sharing a super simple and efficient solution to find the center of a star graph. \uD83D\uDE80 This solution runs in constant time, O(1), and is very easy to understand. Let\u2019s dive in! \uD83C\uDFCA\u200D\u2642\uFE0F

Problem Statement \uD83D\uDCDC
Given an array of edges that represent a star graph, we need to find the center node. The center node is the one that is connected to all other nodes. \uD83C\uDF10
# Example \uD83C\uDF1F
```
Input: edges = [[1,2],[2,3],[4,2]]
Output: 2
Explanation: Node 2 is connected to every other node, so 2 is the center.
```

### Solution Approach \uD83E\uDDE0
In a star graph, the center node will appear in both of the first two edges. So, we just need to check the common node in these two edges. \u2728

### Code \uD83D\uDDA5\uFE0F

```java []
class Solution {
    public int findCenter(int[][] edges) {
        if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {
            return edges[0][0];
        } else {
            return edges[0][1];
        }
    }
}
```
```python []
class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        else:
            return edges[0][1]

```
```c++ []
class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        else:
            return edges[0][1]

```
```ruby []
def find_center(edges)
    if edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]
        edges[0][0]
    else
        edges[0][1]
    end
end

```
```javascript []
var findCenter = function(edges) {
    if (edges[0][0] === edges[1][0] || edges[0][0] === edges[1][1]) {
        return edges[0][0];
    } else {
        return edges[0][1];
    }
};

```
```go []
func findCenter(edges [][]int) int {
    if edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1] {
        return edges[0][0]
    } else {
        return edges[0][1]
    }
}

```
![7abc56.jpg](https://assets.leetcode.com/users/images/75dda32b-0bb2-4121-b355-6254674f89e2_1719453863.270235.jpeg)


</details>
