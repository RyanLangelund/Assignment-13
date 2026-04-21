"""
-----------------------------------------------------------------------
Workout Sprint 6
-----------------------------------------------------------------------
"""


class Workout:
    def __init__(self, exercise, sets, reps, weight):
        self.__exercise = exercise
        self.__sets = sets
        self.__reps = reps
        self.__weight = weight

    def get_exercise(self):
        return self.__exercise

    def get_sets(self):
        return self.__sets

    def get_reps(self):
        return self.__reps

    def get_weight(self):
        return self.__weight

    def set_sets(self, sets):
        if sets > 0:
            self.__sets = sets

    def set_reps(self, reps):
        if reps > 0:
            self.__reps = reps

    def set_weight(self, weight):
        if weight >= 0:
            self.__weight = weight

    def get_summary(self):
        return (
            f"Exercise: {self.__exercise}\n"
            f"Sets: {self.__sets}\n"
            f"Reps: {self.__reps}\n"
            f"Weight: {self.__weight} lbs\n"
        )
