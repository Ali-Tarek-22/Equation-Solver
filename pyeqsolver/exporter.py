import json
from fractions import Fraction
from pathlib import Path

class JSONExporter():
    def __init__(self, output_path, precision = None):
        self.output_path = Path(output_path)
        self.precision = precision

    def _format_value(self, val):
        if isinstance(val, Fraction):
            return str(val)
        if self.precision is not None:
            rounded = round(val, self.precision)
            return 0.0 if rounded == 0 else rounded  # prevent -0.0 in JSON
        return val

    def save(self, solutions, metadata):
        solutions = {
            var: self._format_value(val)
            for var, val in solutions.items()
            }

        metadata = dict(metadata)
        if self.precision is not None:
            metadata["precision"] = self.precision


        result = {"status":"SUCCESS",
                  "metadata":metadata,
                  "solution":solutions}
        with open(self.output_path, 'w') as f:
            json.dump(result, f, indent=2)

    def save_error(self, e):
        result = {
            "status": "ERROR",
            "error_type": type(e).__name__,
            "message": str(e),
            }
        with open(self.output_path, 'w') as f:
            json.dump(result, f, indent=2)
