class ExamRoom:
    def __init__(self, n: int):
        self.examRoom = [(x, n - (x + 1)) for x in range(n)]
        if len(self.examRoom) != 1 and len(self.examRoom) != 0:
            self.examRoom[0] = self.examRoom[0][1:]
            self.examRoom[-1] = self.examRoom[-1][:-1]
        print(self.examRoom)

    def seat(self) -> int:
        # here the first goes to 0 the second goes to last
        # then when u wanna get someone it you select the min cell with the max number of min(left,write) free members.
        # find the first one with the max min(tuple)
        cell_with_closest_occupied = [min(x) for x in self.examRoom]
        cell = max(cell_with_closest_occupied)
        n = cell_with_closest_occupied.index(cell)
        # use it
        self.examRoom[n] = (-1,)

        # update the left values to its right
        i = n - 1
        nv = 0
        while i >= 0 and self.examRoom[i] != (-1,):
            self.examRoom[i] = (
                self.examRoom[i][0],
                nv,
            )  # TODO: there is a problem in this logic
            nv += 1
            i -= 1

        # update the right values to its left
        i = n + 1
        nv = 0
        while i < len(self.examRoom) and self.examRoom[i] != (-1,):
            if i != len(self.examRoom) - 1:
                self.examRoom[i] = (nv, self.examRoom[i][1])
            nv += 1
            i += 1
        # make the tuple => true to be able to know which one is occupied
        print(n)
        return n

    def leave(self, p: int) -> None:
        # we check its left's cell left value and then increase by one and go to its right cells and keep increasing them by one untill we hit an occupied cell or the end
        left_cell = self.examRoom[p - 1]
        hold = 0 if left_cell == (-1,) else left_cell[0]
        hold += 1
        second = self.examRoom[p][1] if len(self.examRoom[p]) > 1 else 0
        self.examRoom[p] = (hold, second)
        i = p + 1
        while i < len(self.examRoom) and self.examRoom[i] != (-1,):
            hold += 1
            self.examRoom[i] = (hold, self.examRoom[i][1])
            i += 1

        # reverse for the right.
        right_cell = self.examRoom[p + 1] if p < len(self.examRoom) - 1 else (-1,)
        hold = 0 if right_cell == (-1,) else right_cell[1]
        hold += 1
        self.examRoom[p] = (self.examRoom[p][0], hold)
        i = p - 1
        while i >= 0 and self.examRoom[i] != (-1,):
            hold += 1
            self.examRoom[i] = (self.examRoom[i][0], hold)
            i -= 1


# Your ExamRoom object will be instantiated and called as such:
ops = ["ExamRoom","seat","seat","seat","leave","leave","seat","seat","seat","seat","seat","seat","seat","seat","seat","leave"]
args = [[10],[],[],[],[0],[4],[],[],[],[],[],[],[],[],[],[0]]
obj = None
res = []
for op, arg in zip(ops, args):
    if op == "ExamRoom":
        obj = ExamRoom(arg[0])
        res.append(None)
    elif op == "seat":
        res.append(obj.seat())
    elif op == "leave":
        obj.leave(arg[0])
        res.append(None)
print(res)
