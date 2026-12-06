from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        queue=deque()
        adj = [[] for _ in range(numCourses)]
        inDegree=[0]*numCourses

        for course,dependancy in prerequisites:
            adj[dependancy].append(course)
            inDegree[course]+=1

        queue=deque([i for i in range(numCourses) if inDegree[i]==0])

        valid_order=[]
        completed_courses=0

        while queue:

            curr_course=queue.popleft()
            valid_order.append(curr_course)
            completed_courses+=1

            for neighbour in adj[curr_course]:
                inDegree[neighbour]-=1

                if inDegree[neighbour] == 0:
                    queue.append(neighbour)
        return valid_order if completed_courses == numCourses else []
            
            
            