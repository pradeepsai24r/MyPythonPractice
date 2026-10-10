# from typing import Iterator


# class Solution:
#     def file_parse(self, file_name):
#         f = open(file_name, "r") 
#         for l in f.readlines():
#             c = len(l)-1
#             print(f"{c} , {l}")
    
#     def _get_large_file_next_line(self, l_file_name) -> Iterator[str]:
#          with open(l_file_name, "r") as fh:
#              for l in fh:
#                  yield l.strip()

#     def large_file_parse(self, l_file_name):
    
#         for lin in self._get_large_file_next_line(l_file_name):
#             print(f"{len(lin)} , {lin}")





# s = Solution()
# s.file_parse("/Users/nachess/Documents/workspace/PythonPrep/sample_log.txt")


# ###### to make it for large files

# s1 = Solution()
# s1.large_file_parse("/Users/nachess/Documents/workspace/PythonPrep/sample_log.txt")



class Solution:

    def _get_next_line(self,f):
        fh = open(f, 'r')
        for line in fh:
            yield line

    def parse_file(self, f):
        for l in self._get_next_line(f):
            print(l)

s = Solution()
s.parse_file("/Users/nachess/Documents/workspace/PythonPrep/sample_log.txt")


l = [1,2,3]
l[0]=10
print(l)





a = [1,2,3]
b = a 
a[1]=22
print(f"b {b}")
print(f"a {a}")
