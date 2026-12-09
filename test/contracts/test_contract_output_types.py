import json
import unittest

from pyoaev import utils
from pyoaev.contracts.contract_config import ContractOutputElement, ContractOutputType


class ContractOutputTypeTest(unittest.TestCase):
    def test_file_wire_label(self):
        # The wire label is a public contract shared with the platform enum and every
        # injector that declares a `file` output; it must stay exactly "file".
        self.assertEqual(ContractOutputType.File.value, "file")
        self.assertEqual(ContractOutputType.File, "file")

    def test_action_output_wire_label(self):
        # The wire label is a public contract shared with the platform enum
        # (io.openaev.database.model.ContractOutputType.ActionOutput); it must stay
        # exactly "action_output".
        self.assertEqual(ContractOutputType.ActionOutput.value, "action_output")
        self.assertEqual(ContractOutputType.ActionOutput, "action_output")

    def test_weakness_wire_label(self):
        # Shared with io.openaev.database.model.ContractOutputType.Weakness; the
        # platform stores it in finding_type, so it must stay exactly "weakness".
        self.assertEqual(ContractOutputType.Weakness.value, "weakness")
        self.assertEqual(ContractOutputType.Weakness, "weakness")

    def test_contract_declaring_a_weakness_output(self):
        element = ContractOutputElement(
            type=ContractOutputType.Weakness,
            field="weaknesses",
            labels=["tls"],
            isFindingCompatible=True,
            isMultiple=True,
        )
        data = json.loads(json.dumps(element, cls=utils.EnhancedJSONEncoder))
        self.assertEqual("weakness", data["type"])
        self.assertEqual("weaknesses", data["field"])
        self.assertTrue(data["isFindingCompatible"])


if __name__ == "__main__":
    unittest.main()
