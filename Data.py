class ProbHash:
    '''Prob'''
    def __init__(self, cap):
        '''init'''
        self.hashtable = cap * [None]
        self.n = cap

    def hashFunction(self, mykey):
        '''hash'''
        try:
            if self.hashtable[mykey] != None:
                return self.hashtable[mykey].id % self.n
            return "Key is empty."
        except IndexError:
            return "List index out of range"


    def rehashFunction(self, hashkey):
        '''rehash'''
        try:
            if self.hashtable[hashkey] != None:
                key = self.hashtable[hashkey].id % self.n
                if key != hashkey:
                    return hashkey
                return "No rehash."
            return "Key is empty."
        except IndexError:
            return "List index out of range"

    def insertData(self, student_obj):
        '''insert'''
        index = student_obj.id % self.n
        while True:
            if self.hashtable[index] == None:
                self.hashtable[index] = student_obj
                print("Insert", student_obj.id, "at index", index)
                break
            if index != self.n:
                index += 1
            else:
                index = 0

    def searchData(self, key):
        '''search'''
        for i, j in enumerate(self.hashtable):
            if j != None:
                if j.id == key:
                    print(f"Found {key} at index {i}")
                    return self.hashtable[i]
        print(f"{key} does not exist.")


class Student:
    '''Student'''
    def __init__(self, id, name, gpa):
        '''init'''
        self.id = id
        self.name = name
        self.gpa = gpa

    def getId(self):
        '''id'''
        print("ID:", self.id)

    def getName(self):
        '''name'''
        print("Name:", self.name)

    def getGpa(self):
        '''gpa'''
        print("GPA:", self.gpa)

    def printDetails(self):
        '''print'''
        self.getId()
        self.getName()
        self.getGpa()

s1 = Student(65070001, "Sandee Boonmak", 3.05)
s2 = Student(65070077, "Somsak Jaidee", 2.78)
s3 = Student(65070021, "Somsri Jaiyai", 3.44)
s4 = Student(65070042, "Sommai Meeboon", 2.89)

myHash = ProbHash(20)
myHash.insertData(s1)
myHash.insertData(s2)
myHash.insertData(s3)
myHash.insertData(s4)

std = myHash.searchData(65070077)
std.printDetails()
print("-------------------------")
std = myHash.searchData(65070021)
std.printDetails()
print("-------------------------")
std = myHash.searchData(65070042)
std.printDetails()
print("-------------------------")
std = myHash.searchData(65070032)

print(myHash.hashFunction(2))
print(myHash.rehashFunction(2))
