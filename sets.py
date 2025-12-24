# frds={"Sasi","rutwi","Hansi","Ganesh"}
# print(type(frds))
# cousins={"Govardhan","Devansh","Poornash","Sasi"}
# print(frds)
# print(frds.union(cousins))
# print(frds.intersection(cousins))
# print(frds.difference(cousins))
# print(cousins.difference(frds))
#
#
# set={1,2,3,4,5,6,7,8}
# set2={1,2,3}
# print(set.issuperset(set2))
# print(set2.issubset(set))

#
# bros={"sasi","rutwi","hansi",}
# print(type(bros))
# print(bros)
# for x in bros:
#     print(x)
# print("sasi" in bros)
# print("Hansi"in bros)

#
# fruits={"apple","pinrapple","banana",}
# flowers={"roja","mandara","dasani","chamanthi"}
# fruits.add("orange")
# print(fruits)
#
# fruits.update(flowers)
# print(fruits)

#
# fruits.remove("roja")
# print(fruits)
# fruits.discard("mandara")
# print(fruits)
#
# x=flowers.pop()
# print(x)
# print(flowers)

nums={1,2,3,4,5,}
words={'a','b','c','d',1,}
# print(nums.union(words))
# print(nums | words)
#
# list=["apple","banana"]
# print(nums.union(list))
#
# print(nums.intersection(words))
# print(nums & words)
# nums.intersection_update(words)
# print(nums)


#
# print(nums.difference(words))
# nums.difference_update(words)
# print(nums)
#
# print(nums.symmetric_difference(words))
# # nums.clear()
# # print(nums)


class pycharm:
    def excecute(self):
        print("run")
        print("compile")


class vscode:
    def excecute(self):
        print("run and compile")
        print("spell")

class student:
    def __init__(self,ide):
        ide.excecute()


idde=pycharm()   
s1=student(idde)