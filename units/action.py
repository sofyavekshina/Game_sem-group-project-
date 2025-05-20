class AbstractAction:
    def tick(self, unit: "AbstractUnit", **kwargs):
        pass

    def action(self, unit: "AbstractUnit", **kwargs):
        pass
