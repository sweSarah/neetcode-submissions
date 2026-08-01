class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
         #Students is fifo  queue #Sandwhich if lifo vs stack
        res = len(students)
        cnt = Counter(students)

        for s in sandwiches:
            if cnt[s] > 0:
                res -= 1
                cnt[s] -=1
            else:
                break
        return res
