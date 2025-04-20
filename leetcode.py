



fruits = [3,3,3,3]

class Solution(object):
    def totalFruit(self, fruits):
        """
        :type fruits: List[int]
        :rtype: int
        """
        big = 0
        for i in range(0,len(fruits)-2):
            inn = []

            if inn

            x1 = fruits[i]
            index2 = 1
            while x1 == fruits[i+index2] and i+index2 < len(fruits):
                index2+=1
            x2 = fruits[i+index2]
            index = i+2
            count = 2
            while index < len(fruits):
                if fruits[index] == x1 or fruits[index] == x2:
                    count +=1
                    index += 1
                else:
                    break
            if count > big:
                big = count
        if len(fruits)<=2:
            return len(fruits)
        return big


