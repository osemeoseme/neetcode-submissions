class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
                # verify if length is equal
        if len(s) != len(t):
            return False

        # initialize empty dicts
        s_dict, t_dict = {}, {}

        # since len is equal we can iterate thorough each element of array
        for i in range(len(s)):
            # create a value in dict with {'array_element':'number_of_occurences'}
            # if array_element is not present in dict - create it with value 1
            # add 1 to the current count. If no value - add 1 to the 0
            s_dict[s[i]] = 1 + s_dict.get(s[i], 0) 
            t_dict[t[i]] = 1 + t_dict.get(t[i], 0)

        return s_dict == t_dict



        