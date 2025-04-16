from units import units


class AbstractAction:
    def tick(self, unit: units.AbstractUnit, **kwargs):
        pass

    def action(self, unit: units.AbstractUnit, **kwargs):
        pass
