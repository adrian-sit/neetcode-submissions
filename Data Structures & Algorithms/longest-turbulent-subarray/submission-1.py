class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        maxturbulence = 1
        rule = 0
        for i in range(len(arr) - 1):
            if arr[i] == arr[i + 1]:
                rule = 0
                continue
            if rule == 0:
                if (arr[i] < arr[i + 1] and i % 2 == 0) or (arr[i] > arr[i + 1] and i % 2 == 1):
                    rule = 1
                else:
                    rule = 2
                turbulence = 2
            elif rule == 1:
                if (arr[i] < arr[i + 1] and i % 2 == 0) or (arr[i] > arr[i + 1] and i % 2 == 1):
                    turbulence += 1
                else:
                    rule = 2
                    turbulence = 2
            else:
                if (arr[i] < arr[i + 1] and i % 2 == 1) or (arr[i] > arr[i + 1] and i % 2 == 0):
                    turbulence += 1
                else:
                    rule = 1
                    turbulence = 2
            maxturbulence = max(maxturbulence, turbulence)

        return maxturbulence