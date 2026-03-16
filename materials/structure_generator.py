from materials.prototype_library import get_random_prototype


class StructureGenerator:

    def assign_structure(self,candidate):

        prototype = get_random_prototype()

        candidate["prototype"] = prototype

        return candidate