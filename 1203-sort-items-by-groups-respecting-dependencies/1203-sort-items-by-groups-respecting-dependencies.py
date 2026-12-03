
class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1
                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        def topoSort(graph, indegree):
            queue = [i for i in range(len(indegree)) if indegree[i] == 0]
            result = []

            while queue:
                node = queue.pop(0)
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        queue.append(nei)

            return result if len(result) == len(indegree) else []

        groupOrder = topoSort(groupGraph, groupIndegree)
        itemOrder = topoSort(itemGraph, itemIndegree)

        if not groupOrder or not itemOrder:
            return []

        groupedItems = [[] for _ in range(m)]

        for item in itemOrder:
            groupedItems[group[item]].append(item)

        result = []

        for g in groupOrder:
            result.extend(groupedItems[g])

        return result
