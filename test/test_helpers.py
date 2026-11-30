import unittest
from unittest.mock import MagicMock, patch

import pyoaev.helpers as module


class OpenAEVDetectionHelperTest(unittest.TestCase):
    def test_init(self):
        logger = MagicMock()
        relevant_signatures_types = [MagicMock()]

        helper = module.OpenAEVDetectionHelper(
            logger=logger, relevant_signatures_types=relevant_signatures_types
        )

        self.assertEqual(helper.logger, logger)
        self.assertEqual(helper.relevant_signatures_types, relevant_signatures_types)

    @patch.object(
        module.OpenAEVDetectionHelper, "_match_alert_elements_for_command_line"
    )
    @patch.object(module.OpenAEVDetectionHelper, "_match_alert_elements_original")
    def test_match_alert_elements_original_true(
        self, m_match_alert_elements_original, m_match_alert_elements_for_command_line
    ):
        m_match_alert_elements_original.return_value = True

        logger = MagicMock()
        relevant_signatures_types = [MagicMock()]

        helper = module.OpenAEVDetectionHelper(
            logger=logger, relevant_signatures_types=relevant_signatures_types
        )

        signature = MagicMock()
        signatures = [signature]
        alert_data = MagicMock()

        match = helper.match_alert_elements(signatures, alert_data)

        self.assertTrue(match)
        m_match_alert_elements_original.assert_called_once_with(signatures, alert_data)
        m_match_alert_elements_for_command_line.assert_not_called()

    @patch.object(
        module.OpenAEVDetectionHelper, "_match_alert_elements_for_command_line"
    )
    @patch.object(module.OpenAEVDetectionHelper, "_match_alert_elements_original")
    def test_match_alert_elements_command_line_true(
        self, m_match_alert_elements_original, m_match_alert_elements_for_command_line
    ):
        m_match_alert_elements_original.return_value = False
        m_match_alert_elements_for_command_line.return_value = True

        logger = MagicMock()
        relevant_signatures_types = [MagicMock()]

        helper = module.OpenAEVDetectionHelper(
            logger=logger, relevant_signatures_types=relevant_signatures_types
        )

        signature = MagicMock()
        signatures = [signature]
        alert_data = MagicMock()

        match = helper.match_alert_elements(signatures, alert_data)

        self.assertTrue(match)
        m_match_alert_elements_original.assert_called_once_with(signatures, alert_data)
        m_match_alert_elements_for_command_line.assert_called_once_with(
            signatures, alert_data
        )

    @patch.object(
        module.OpenAEVDetectionHelper, "_match_alert_elements_for_command_line"
    )
    @patch.object(module.OpenAEVDetectionHelper, "_match_alert_elements_original")
    def test_match_alert_elements_false(
        self, m_match_alert_elements_original, m_match_alert_elements_for_command_line
    ):
        m_match_alert_elements_original.return_value = False
        m_match_alert_elements_for_command_line.return_value = False

        logger = MagicMock()
        relevant_signatures_types = [MagicMock()]

        helper = module.OpenAEVDetectionHelper(
            logger=logger, relevant_signatures_types=relevant_signatures_types
        )

        signature = MagicMock()
        signatures = [signature]
        alert_data = MagicMock()

        match = helper.match_alert_elements(signatures, alert_data)

        self.assertFalse(match)
        m_match_alert_elements_original.assert_called_once_with(signatures, alert_data)
        m_match_alert_elements_for_command_line.assert_called_once_with(
            signatures, alert_data
        )

    def test_match_alert_elements_original_common_signature(self):
        logger = MagicMock()
        relevant_signatures_types = ["parent_process_name"]

        helper = module.OpenAEVDetectionHelper(
            logger=logger, relevant_signatures_types=relevant_signatures_types
        )

        signature_one = {"type": "parent_process_name", "value": "target_to_match"}
        signature_two = {"type": "hostname", "value": "lorem.ipsum"}

        signatures = [signature_one, signature_two]
        alert_data = {
            "parent_process_name": {"type": "simple", "data": "target_to_match"}
        }

        match = helper._match_alert_elements_original(signatures, alert_data)

        self.assertTrue(match)

    def test_match_alert_elements_original_common_signature_no_match(self):
        logger = MagicMock()
        relevant_signatures_types = ["parent_process_name"]

        helper = module.OpenAEVDetectionHelper(
            logger=logger, relevant_signatures_types=relevant_signatures_types
        )

        signature_one = {"type": "parent_process_name", "value": "target_to_match"}
        signature_two = {"type": "hostname", "value": "lorem.ipsum"}

        signatures = [signature_one, signature_two]
        alert_data = {
            "parent_process_name": {"type": "simple", "data": "different_process"}
        }

        match = helper._match_alert_elements_original(signatures, alert_data)

        self.assertFalse(match)

    def test_match_alert_elements_original_no_common_signature(self):
        logger = MagicMock()
        relevant_signatures_types = ["parent_process_name"]

        helper = module.OpenAEVDetectionHelper(
            logger=logger, relevant_signatures_types=relevant_signatures_types
        )

        signature_two = {"type": "hostname", "value": "testdata"}

        signatures = [signature_two]
        alert_data = {"hostname": {"type": "simple", "data": "testdata"}}

        match = helper._match_alert_elements_original(signatures, alert_data)

        self.assertFalse(match)
