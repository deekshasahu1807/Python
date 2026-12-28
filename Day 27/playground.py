class Playground:
    def __init__(self, **kw):
        self.swing = kw.get("swing")
        self.slide = kw.get("slide")
        self.monkey_hop = kw.get("monkey_hop")
        self.see_saw = kw.get("see_saw")
        self.gym_park = kw.get("gym_park")
        self.add()
        self.calculate()

        print(kw)

    # Unlimited positional arguments
    def add(self, *args):
        # print(args[0])
        sum = 0
        for n in args:
            sum += n
        return sum

    # Keyword arguments **kwargs, this means that the parameters will contain value in the format of dictionary where there
    # will be a key value pair; For Example:
    #  calculate(add=3, multiply=5) so the value will be treated as {'add': 3, 'multiply': 5}
    def calculate(self, **kwargs):
        # print(kwargs)
        # print(kwargs['add'])
        result = 0
        for (key, value) in kwargs.items():
            # print(f"Key : {key}, Value: {value}")
            if key == "add":
                result += value
            elif key == "multiply":
                result *= value
            elif key == "divide":
                result /= value
            elif key == "subtract":
                result -= value
            else:
                result = value
        return result