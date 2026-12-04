class Parser:
    def __init__(self, filename):
        with open(filename, encoding="utf-8") as f:
            self.lines = []
            for line in f:
                cleaned = line.split("//")[0].replace(" ", "").replace("\t", "").strip()
                if cleaned:
                    self.lines.append(cleaned)
        self.index = -1
        self.current = None

    def hasMoreInstructions(self):
        return self.index + 1 < len(self.lines)

    def advance(self):
        self.index += 1
        self.current = self.lines[self.index]

    def instructionType(self):
        if self.current.startswith("@"):
            return "A_INSTRUCTION"
        if self.current.startswith("(") and self.current.endswith(")"):
            return "L_INSTRUCTION"
        return "C_INSTRUCTION"

    def symbol(self):
        return self.current.strip("@()")

    def dest(self):
        if "=" not in self.current:
            return ""
        return self.current.split("=", 1)[0]

    def comp(self):
        right_side = self.current.split("=", 1)[-1]
        return right_side.split(";", 1)[0]

    def jump(self):
        if ";" not in self.current:
            return ""
        return self.current.split(";", 1)[1]